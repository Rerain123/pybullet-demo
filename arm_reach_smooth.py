import genesis as gs
import numpy as np

gs.init(backend=gs.cuda)

scene = gs.Scene(
    show_viewer=True,
    viewer_options=gs.options.ViewerOptions(
        camera_pos=(2.0, 1.0, 1.5),
        camera_lookat=(0.4, 0, 0.3),
        camera_fov=45,
    ),
    rigid_options=gs.options.RigidOptions(dt=0.01),
)

plane = scene.add_entity(gs.morphs.Plane())

franka = scene.add_entity(
    gs.morphs.MJCF(file="xml/franka_emika_panda/panda.xml"),
)

target = scene.add_entity(
    gs.morphs.Box(
        pos=(0.5, 0.0, 0.1),
        size=(0.05, 0.05, 0.05),
        fixed=True,
    ),
)

scene.build()

# 初始姿态
default_pos = np.array([0, -0.5, 0, -2.0, 0, 1.5, 0.7, 0.04, 0.04])
franka.set_dofs_position(default_pos)

# 先让机械臂在初始姿态稳定 100 步
for i in range(100):
    franka.control_dofs_position(default_pos)
    scene.step()

# IK 求解目标关节角度
end_effector = franka.get_link("hand")
target_pos = np.array([0.5, 0.0, 0.25])
ik_result = franka.inverse_kinematics(
    link=end_effector,
    pos=target_pos,
)
ik_result = ik_result.cpu().numpy()

# 关键：从当前位置插值到目标位置，产生平滑运动
steps = 200  # 用 200 步走完这段路
for i in range(steps):
    # t 从 0 到 1，表示完成进度
    t = i / steps
    # 线性插值：current = start + t * (end - start)
    interpolated = default_pos + t * (ik_result - default_pos)
    franka.control_dofs_position(interpolated)
    scene.step()

# 到达目标后保持 1000 步
for i in range(1000):
    franka.control_dofs_position(ik_result)
    scene.step()