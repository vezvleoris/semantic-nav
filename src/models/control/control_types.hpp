#pragma once

// 모든 단위계는 SI 단위계로 통일 

namespace semantic_nav {

struct Pose2D {
    double x{}; // m
    double y{}; // m 
    double yaw{}; // rad 
};

struct Point2D {
    double x{};
    double y{};
};

struct Twist2D {
    double v{}; // m/s
    double omega{}; // rad/s
};

struct WheelVelocity {
    double left{};
    double right{};
};

struct MotionLimits { 
    double max_v;
    double max_omega;
    double max_a;
    double max_alpha;
};

}