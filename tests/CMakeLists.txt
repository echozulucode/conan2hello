# This subdir is entered only if BUILD_TESTING is ON.
find_package(GTest CONFIG REQUIRED)

add_executable(hello_tests test_hello.cpp)
target_link_libraries(hello_tests PRIVATE hello::hello GTest::gtest GTest::gtest_main)
target_compile_features(hello_tests PRIVATE cxx_std_17)

include(GoogleTest)
gtest_discover_tests(hello_tests)
