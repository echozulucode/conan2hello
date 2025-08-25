#include <gtest/gtest.h>
#include "hello/hello.h"

TEST(Hello, Greet) {
    EXPECT_EQ(hello::greet("World"), "Hello, World!");
}

TEST(Hello, Add) {
    EXPECT_EQ(hello::add(2, 3), 5);
    EXPECT_NE(hello::add(2, 3), 6);
}
