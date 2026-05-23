cmake_minimum_required(VERSION 3.8)
project(ros2_cpp_node)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

list(APPEND CMAKE_PREFIX_PATH "/opt/ros/humble")

find_package(rclcpp REQUIRED)

add_executable(ros2_cpp_node ros2_cpp_node.cpp)
target_link_libraries(ros2_cpp_node rclcpp::rclcpp)

install(TARGETS
  ros2_cpp_node
  RUNTIME DESTINATION bin
)
