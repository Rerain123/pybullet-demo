import genesis as gs
import numpy as np

gs.init(backend=gs.cuda)

scene = gs.Scene(
    show_viewer=True,
    viewer_options=gs.options.ViewerOptions(
        camera_pos=(2.5, 0, 1.5),
        camera_lookat=(0, 0, 0.5),
        camera_fov=40,
    ),
    rigid_options=gs.options.RigidOptions(
        dt=0.01,
    ),
)

plane = scene.add_entity(gs.morphs.Plane())

franka = scene.add_entity(
    gs.morphs.MJCF(file="xml/franka_emika_panda/panda.xml"),
)

scene.build()

# Franka 有 7 个关节 + 2 个夹爪关节，共 9 个
# 先设置一个"站直"的初始姿态
default_pos = np.array([0, -0.5, 0, -2.0, 0, 1.5, 0.7, 0.04, 0.04])
franka.set_dofs_position(default_pos)

# 主循环：让第一个关节缓慢旋转
for i in range(3000):
    # 计算目标位置：第一个关节做正弦波运动
    target = default_pos.copy()
    target[0] = np.sin(i * 0.01) * 0.8  # 第一关节左右摆动

    franka.control_dofs_position(target)
    scene.step()