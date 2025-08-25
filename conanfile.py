from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, CMakeDeps, cmake_layout

class HelloConan(ConanFile):
    name = "hello"
    version = "0.1.0"
    package_type = "library"

    settings = "os", "arch", "compiler", "build_type"
    options = {"shared": [True, False]}
    default_options = {"shared": False}

    exports_sources = "CMakeLists.txt", "cmake/*", "include/*", "src/*", "tests/*"

    # Use CMake toolchain + deps
    generators = "CMakeToolchain", "CMakeDeps"

    def layout(self):
        cmake_layout(self)

    # Put GoogleTest as a test requirement only (not a runtime dependency of the lib)
    def build_requirements(self):
        self.test_requires("gtest/1.15.0")

    def build(self):
        # Configure + build + run tests (CTest)
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
        # If BUILD_TESTING was enabled, ctest will run
        cmake.test()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["hello"]
