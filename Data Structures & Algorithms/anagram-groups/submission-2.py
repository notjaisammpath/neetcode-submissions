class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = []
        d = {}
        for st in strs:
            srt = "".join(sorted(st))
            if srt in d:
                d[srt].append(st)
            else:
                d[srt] = [st]
        return [v for k, v in d.items()]

        