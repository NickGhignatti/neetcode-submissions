class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        charDict = {}
        windowLen = len(s1)

        for char in s1:
            if not charDict.get(char):
                charDict[char] = 0
            charDict[char] += 1

        for i in range(len(s2)):
            currentStringDict = {}

            for char in s2[i:i+windowLen]:
                if not currentStringDict.get(char):
                    currentStringDict[char] = 0
                currentStringDict[char] += 1
            
            if charDict == currentStringDict:
                return True

        return False