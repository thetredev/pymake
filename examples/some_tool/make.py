import os
import sys

from pymake import CC, Target

# @Target.create(
#     name="some_tool",
#     cc="gcc",
#     binary=Binary.EXECUTABLE,
#     sources=["src/main.cpp"]
# )
# def some_tool(target: Target) -> TargetResult:
#     print(f"BEFORE CONFIGURE {target.name}")
#     target.configure() # Configure the build target with necessary options, kwargs=cli options
#     print(f"AFTER CONFIGURE {target.name}")

#     print(f"BEFORE BUILD {target.name}")
#     target.build() # Build the configured target, kwargs=cli options
#     print(f"AFTER BUILD {target.name}")

#     return TargetResult.OK


#shutil.rmtree("build", ignore_errors=True)
#os.makedirs("build", exist_ok=True)



some_tool = Target("some_tool", CC("g++"))

os.makedirs(some_tool.output_path, exist_ok=True)
some_tool.cc("src/**/*.cpp")

args = sys.argv[1:] if len(sys.argv) > 1 else []
some_tool(*args)
