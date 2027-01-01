from pathlib import Path
from string import Template

import yaml

ROOT = Path(__file__).resolve().parents[2]

CONFIG_PATH = ROOT / "config" / "2wd.yaml"
TEMPLATE_PATH = ROOT / "sim" / "models" / "2wd" / "model.sdf.in"
OUTPUT_PATH = ROOT / "sim" / "models" / "2wd" / "model.sdf"

def load_config():
    with open(CONFIG_PATH, "r") as f:
        config = yaml.safe_load(f)

    return config["robot"]
def build_params(robot):
    # ====================
    # 원본 파라미터
    # ====================

    # Geometry
    length = robot["geometry"]["length"]
    width = robot["geometry"]["width"]
    wheel_radius = robot["geometry"]["wheel_radius"]
    wheel_separation = robot["geometry"]["wheel_separation"]

    # Dynamics
    mass = robot["dynamics"]["mass"]
    inertia_z = robot["dynamics"]["inertia_z"]
    com_height = robot["dynamics"]["center_of_mass_height"]
    friction = robot["dynamics"]["friction_coefficient"]
    gravity = robot["dynamics"]["gravity"]

    # Limits
    max_v = robot["limits"]["max_linear_velocity"]
    max_w = robot["limits"]["max_angular_velocity"]
    max_a = robot["limits"]["max_linear_acceleration"]
    max_alpha = robot["limits"]["max_angular_acceleration"]

    # Camera
    camera_height = robot["camera"]["mounting_height"]

    # Frequency
    control_hz = robot["control"]["frequency_hz"]
    simulation_hz = robot["simulation"]["frequency_hz"]


    # ====================
    # 파생 파라미터
    # ====================

    # Geometry
    left_wheel_y = wheel_separation / 2
    right_wheel_y = -wheel_separation / 2
    base_z = wheel_radius

    # Local coordinates
    com_local_z = com_height - base_z
    camera_local_z = camera_height - base_z

    # Time step
    control_dt = 1.0 / control_hz
    simulation_dt = 1.0 / simulation_hz
    return {
    "length": length,
    "width": width,
    "wheel_radius": wheel_radius,
    "wheel_separation": wheel_separation,
    "mass": mass,
    "inertia_z": inertia_z,
    "com_height": com_height,
    "friction": friction,
    "gravity": gravity,
    "max_v": max_v,
    "max_w": max_w,
    "max_a": max_a,
    "max_alpha": max_alpha,
    "camera_height": camera_height,
    "control_hz": control_hz,
    "simulation_hz": simulation_hz,
    "left_wheel_y": left_wheel_y,
    "right_wheel_y": right_wheel_y,
    "base_z": base_z,
    "com_local_z": com_local_z,
    "camera_local_z": camera_local_z,
    "control_dt": control_dt,
    "simulation_dt": simulation_dt
}

def generate_model(params):
    template = Template(TEMPLATE_PATH.read_text())

    model = template.substitute(params)

    OUTPUT_PATH.write_text(model)


# 파라미터 로딩 테스트용 (실행: python3 launch/generate_model.py)
if __name__ == "__main__":
    robot = load_config()
    params = build_params(robot)

    for key, value in params.items():
        print(f"{key}: {value}") 