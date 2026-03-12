cmake_minimum_required(VERSION 3.15)

project(testgtest)

find_package(GTest REQUIRED)

add_executable(testgtest test.cpp)

target_link_libraries(testgtest
    GTest::gtest
    GTest::gtest_main
)
