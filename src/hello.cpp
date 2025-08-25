#include "hello/hello.h"

namespace hello {
std::string greet(const std::string& name) {
    return "Hello, " + name + "!";
}
int add(int a, int b) { return a + b; }
}  // namespace hello
