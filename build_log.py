from pathlib import Path

build_logs = {
    1024: "logs/1024.log",
    1025: "logs/1025.log",
    1026: "logs/1026.log",
}


def get_build_path(build_id: int) -> str | None:
    return build_logs.get(build_id)


def read_build_log(path: str) -> str | None:
    file = Path(path)
    try:
        return file.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None


def add_line_numbers(content: str) -> str:
    items = content.splitlines()
    result = []
    for index, item in enumerate(items, start=1):
        result.append(f"{index}: {item}")
    return "\n".join(result)


def get_build_log(build_id: int) -> str:
    """根据正整数构建编号获取带行号的构建日志。
    用于查询构建结果和分析构建失败原因。
    找不到构建记录时返回 not_found。
    编号不合法时返回 invalid_build_id。
    """
    print("run get_build_log function", build_id)
    if type(build_id) is not int or build_id <= 0:
        return "invalid_build_id"
    path = get_build_path(build_id)
    if path is None:
        return "not_found"
    content = read_build_log(path)
    if content is None:
        return "not_found"
    return add_line_numbers(content)
