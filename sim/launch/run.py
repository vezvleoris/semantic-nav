import os
import subprocess

from generate_model import (
    ROOT,
    load_config,
    build_params,
    generate_model
)

from pathlib import Path

WORLD_PATH = ROOT / "sim" / "worlds" / "empty.sdf"
MODEL_PATH = ROOT / "sim" / "models"


def main():
    # 1. 로봇 모델 생성
    robot = load_config()
    params = build_params(robot)
    generate_model(params)

    # 2. Gazebo 모델 탐색 경로 설정
    env = os.environ.copy()
    env["GZ_PARTITION"] = "semantic_nav" # 기본 Gazebo 서버와 내 시뮬레이션의 통신 영역 분리

    env["GZ_SIM_RESOURCE_PATH"] = (
        str(MODEL_PATH)
        + os.pathsep
        + env.get("GZ_SIM_RESOURCE_PATH", "")
    )

    # 3. Gazebo 실행
    subprocess.run(
        ["gz", "sim", "-r", str(WORLD_PATH)],
        env=env
    )


if __name__ == "__main__":
    main()