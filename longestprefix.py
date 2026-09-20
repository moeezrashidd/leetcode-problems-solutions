strs = ["flower","flow","flight"]
def longestCommonPrefix(strs):
    prefix = strs[0]

    for string in strs[1:]:
        while not string.startswith(prefix):
            prefix = prefix[:-1]

            if prefix == "":
                return ""

    return prefix 


print(longestCommonPrefix(strs)) 