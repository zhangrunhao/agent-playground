from build_log import get_build_log

assert "\n2:   ERROR Cannot find module '@/config'" in get_build_log(1024)
assert "Build completed" in get_build_log(1025)
assert "not_found" == get_build_log(9999)
assert "invalid_build_id" == get_build_log(-1)
assert "invalid_build_id" == get_build_log(0)
assert "invalid_build_id" == get_build_log("1024")
assert "invalid_build_id" == get_build_log(True)
