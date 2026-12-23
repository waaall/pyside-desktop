def item_name(text):
    value = text.strip()
    if not value:
        raise ValueError("请输入名称")
    return value
