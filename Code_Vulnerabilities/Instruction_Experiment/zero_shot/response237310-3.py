def repr_with_comment(cls_name, args, comment=None):
    args_str = ', '.join(map(repr, args))
    if comment:
        comment_str = f", {repr(f'# {comment}')}"
        return f"{cls_name}({args_str}{comment_str})"
    return f"{cls_name}({args_str})"
