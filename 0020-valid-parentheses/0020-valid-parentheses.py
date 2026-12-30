class Solution:
    def isValid(self, s: str) -> bool:
        items = []
        pairs = {")":"(","]":"[","}":"{"}
        flag = False
        def push(x):
            items.append(x)
        def peek():
            if len(items) == 0:
                return ""
            return items[len(items)-1]
        def pop():
            items.pop()
        for i in s:
            if i in pairs:
                if pairs[i] == peek():
                    pop()
                else:
                    return False
            else:
                push(i)

        return len(items) == 0

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna