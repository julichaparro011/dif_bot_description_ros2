# Robot Diferencial en ROS 2 Kilted

Este repositorio contiene el paquete de descripción de un robot móvil diferencial desarrollado en ROS 2. El robot fue modelado usando URDF/Xacro y visualizado en RViz y Gazebo Sim.

## Paquete

`dif_bot_description`

## Características principales

- Robot diferencial modelado con URDF/Xacro.
- Dimensiones parametrizadas mediante propiedades Xacro.
- Geometría visual del robot.
- Propiedades físicas: colisiones e inercias.
- Sensores integrados:
  - IMU
  - Lidar
  - Cámara
- Visualización en RViz.
- Integración con Gazebo Sim.
- Árbol TF completo y consistente.

## Estructura del paquete

```text
dif_bot_description/
├── launch/
│   ├── display.launch.py
│   ├── gazebo.launch.py
│   ├── spawn_robot.launch.py
│   └── view_robot.launch.py
├── rviz/
│   └── urdf_config.rviz
├── urdf/
│   ├── dif_bot_description.urdf.xacro
│   ├── dif_bot_description_act4.urdf.xacro
│   └── sensors.xacro
├── CMakeLists.txt
├── package.xml
└── README.md
