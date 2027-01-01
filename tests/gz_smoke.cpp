#include <iostream>

#include <gz/transport.hh>
#include <gz/msgs/odometry.pb.h>

void onOdometry(const gz::msgs::Odometry& msg)
{
    const auto& position = msg.pose().position();

    std::cout << "x: " << position.x()
              << " y: " << position.y()
              << std::endl;
}

int main()
{
    gz::transport::Node node;

    if (!node.Subscribe("/odom", onOdometry))
    {
        std::cerr << "Failed to subscribe" << std::endl;
        return 1;
    }

    std::cout << "Listening to odometry..." << std::endl;

    gz::transport::waitForShutdown();

    return 0;
}