set(CMAKE_SYSTEM_NAME Windows)
set(CMAKE_SYSTEM_PROCESSOR ARM64)
# Configure these from a Windows/LLVM or aarch64 MinGW environment.
set(CMAKE_C_COMPILER aarch64-w64-mingw32-gcc CACHE FILEPATH "ARM64 C compiler")
set(CMAKE_CXX_COMPILER aarch64-w64-mingw32-g++ CACHE FILEPATH "ARM64 C++ compiler")
set(CMAKE_RC_COMPILER aarch64-w64-mingw32-windres CACHE FILEPATH "ARM64 resource compiler")
