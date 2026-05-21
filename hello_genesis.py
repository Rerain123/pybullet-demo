import genesis as gs

# 1. 初始化 Genesis
gs.init(backend=gs.cpu)  # 先用 CPU，稳定优先

# 2. 创建一个场景
scene = gs.Scene(show_viewer=True)

# 3. 添加地面
plane = scene.add_entity(gs.morphs.Plane())

# 4. 添加一个球，从高处落下
ball = scene.add_entity(
    gs.morphs.Sphere(
        pos=(0, 0, 3),  # 初始位置：距地面 1.5 米
        radius=0.1,
    )
)

# 5. 构建场景（必须在 step 之前调用）
scene.build()

# 6. 仿真主循环：跑 1000 步
for i in range(3000):
    scene.step()