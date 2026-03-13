from conan import ConanFile
from conan.tools.files import get, copy
from conan.tools.cmake import CMake, cmake_layout
import os

class GTestConan(ConanFile):
    name = "gtest"
    version = "1.17.0"
    package_type = "library"

    settings = "os", "arch", "compiler", "build_type"
    
    options = {"shared": [True, False]}
    default_options = {"shared": False}

    #exports_sources = "CMakeLists.txt"

    generators = "CMakeToolchain", "CMakeDeps"

    def layout(self):
        cmake_layout(self)
    
    def build_requirements(self):
        self.tool_requires("cmake/4.2.3")

    def source(self):
        url = "https://github.com/google/googletest/releases/download/v1.17.0/googletest-1.17.0.tar.gz"
        get(self, url, strip_root=True)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        copy(self, "*.h", src=os.path.join(self.source_folder, "googletest", "include"),
             dst=os.path.join(self.package_folder, "include"))
        copy(self, "*.a", src=self.build_folder,
             dst=os.path.join(self.package_folder, "lib"), keep_path=False)
        copy(self, "*.lib", src=self.build_folder,
             dst=os.path.join(self.package_folder, "lib"), keep_path=False)

    def package_info(self):
        self.cpp_info.components["gtest"].libs = ["gtest"]
        self.cpp_info.components["gtest_main"].libs = ["gtest_main"]

        self.cpp_info.components["gtest"].set_property("cmake_target_name", "GTest::gtest")
        self.cpp_info.components["gtest_main"].set_property("cmake_target_name", "GTest::gtest_main")
        self.cpp_info.components["gtest_main"].requires = ["gtest"]
