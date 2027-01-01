cmake_minimum_required(VERSION 3.16)

project(semantic_nav LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(gz-transport13 REQUIRED)
find_package(gz-msgs10 REQUIRED)

add_executable(gz_smoke
    tests/gz_smoke.cpp
)

target_link_libraries(gz_smoke PRIVATE
    gz-transport13::core
    gz-msgs10::gz-msgs10
)