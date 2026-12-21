from pathlib import Path

build_logs = {
    1024: "logs/1024.log",
    1025: "logs/1025.log",
}


def get_build_path(build_id: int) -> str:
    return build_logs.get(build_id, "not_found")


def read_build_log(build_id: int) -> str:
    path = get_build_path(build_id)
    if path == "not_found":
        return path
    file = Path(path)
    if not file.exists():
        return "not_found"
    return file.read_text(encoding="utf-8")


def add_line_numbers(content: str) -> str:
    if content == "not_found":
        return "not_found"
    items = content.splitlines()
    result = []
    for index, item in enumerate(items, start=1):
        result.append(f"{index}: {item}")
    return "\n".join(result)


content = read_build_log(1024)
result = add_line_numbers(content)
print(repr(result))
assert "\n2:   ERROR Cannot find module '@/config'" in result


# assert "Cannot find module" in read_build_log(1024)
# assert "Build completed" in read_build_log(1025)
# assert "not_found" == read_build_log(9999)


# file = Path("logs/1025.log")
# print(file.exists())
# print(content)
# print(repr(content))
# print(type(content))

# print(get_build_path(1024))

# assert get_build_path(1024) == "logs/1024.log"
# assert get_build_path(9999) == "not found"

# def get_status(code: int) -> str:
#     if code == 0:
#         return "success"
#     return "fail"


# result = get_status(0)

# print(result)

# # assert get_status(0) == "fail"


# def get_build_name(build_id: int) -> str:
#     return f"构建 {build_id}"


# print(get_build_name(1024))
# assert get_build_name(1024) == "构建 1024"
