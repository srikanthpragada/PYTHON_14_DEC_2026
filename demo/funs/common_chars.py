def common(st1 : str, st2: str) -> str:
     common_chars = set(st1) & set(st2)
     return  "".join(common_chars)


print( common('abce', 'bcde'))
