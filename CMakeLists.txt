cmake_minimum_required(VERSION 3.20)
project(hello LANGUAGES CXX VERSION 0.1.0)

include(GNUInstallDirs)

# Library
add_library(hello)
add_library(hello::hello ALIAS hello)
target_sources(hello PRIVATE src/hello.cpp)
target_include_directories(hello PUBLIC $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
                                   $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>)
target_compile_features(hello PUBLIC cxx_std_17)

# Install (headers + lib + CMake package)
install(TARGETS hello
        EXPORT helloTargets
        ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
        LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR})
install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
install(EXPORT helloTargets
        NAMESPACE hello::
        DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/hello)

include(CMakePackageConfigHelpers)
write_basic_package_version_file(
  "${CMAKE_CURRENT_BINARY_DIR}/helloConfigVersion.cmake"
  VERSION ${PROJECT_VERSION}
  COMPATIBILITY SameMajorVersion
)
configure_file(
  "${CMAKE_CURRENT_SOURCE_DIR}/cmake/helloConfig.cmake.in"
  "${CMAKE_CURRENT_BINARY_DIR}/helloConfig.cmake"
  @ONLY
)
install(FILES
  "${CMAKE_CURRENT_BINARY_DIR}/helloConfig.cmake"
  "${CMAKE_CURRENT_BINARY_DIR}/helloConfigVersion.cmake"
  DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/hello
)

# Tests (discover via Conan->CMakeDeps)
include(CTest)
if(BUILD_TESTING)
  add_subdirectory(tests)
endif()
