def calculate_usage(token_usages: list) -> dict:
    lack_cache_hit_tokens = False
    result = {
        "input_tokens": 0,
        "output_tokens": 0,
        "cache_hit_tokens": 0,
        "total_tokens": 0,
    }
    for item in token_usages:
        result["input_tokens"] += item["input_tokens"]
        result["output_tokens"] += item["output_tokens"]
        if item.get("cache_hit_tokens") is None:
            lack_cache_hit_tokens = True
        else:
            result["cache_hit_tokens"] += item["cache_hit_tokens"]
        result["total_tokens"] = (
            result["total_tokens"] + item["input_tokens"] + item["output_tokens"]
        )
    if lack_cache_hit_tokens:
        return {**result, "cache_hit_tokens": None}
    return result


def calculate_cost(token_usage: dict) -> dict | None:
    if token_usage.get("cache_hit_tokens") is None:
        return None
    result = {
        "cache_hit_cost": 0,
        "cache_miss_cost": 0,
        "output_cost": 0,
        "total_cost": 0,
    }
    result["cache_hit_cost"] = token_usage["cache_hit_tokens"] / 1000000 * 0.02
    result["cache_miss_cost"] = (
        (token_usage["input_tokens"] - token_usage["cache_hit_tokens"]) / 1000000 * 1
    )
    result["output_cost"] = token_usage["output_tokens"] / 1000000 * 4
    result["total_cost"] = (
        result["cache_hit_cost"] + result["cache_miss_cost"] + result["output_cost"]
    )
    return result
