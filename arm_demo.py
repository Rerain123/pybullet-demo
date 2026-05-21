import genesis as gs

gs.init(backend=gs.cpu)

scene = gs.Scene(
    show_viewer=True,
    viewer_options=gs.options.ViewerOptions(
        camera_pos=(2.5, 0, 1.5),   # 摄像机位置
        camera_lookat=(0, 0, 0.5),  # 摄像机看向哪里
        camera_fov=40,
    ),
)

# 地面
plane = scene.add_entity(gs.morphs.Plane())

# 加载 Franka 机械臂（Genesis 内置，不需要下载）
franka = scene.add_entity(
    gs.morphs.MJCF(file="xml/franka_emika_panda/panda.xml"),
)

scene.build()

# 让机械臂保持静止，跑 2000 步
for i in range(2000):
    scene.step()