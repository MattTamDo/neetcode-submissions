from collections import deque
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph={i:set() for word in words for i in word}
        indegree={i:0 for i in graph}
        #compare adjacent word
        for i in range(len(words)-1):
            word1=words[i]
            word2=words[i+1]
            
            #invalid:
            if len(word1)>len(word2) and word1.startswith(word2):
                return ""
            for j in range(min(len(word1),len(word2))):
                c1=word1[j]
                c2=word2[j]
                if c1!=c2:
                    if c2 not in graph[c1]:
                        graph[c1].add(c2)
                        indegree[c2]+=1
                    break
        queue=deque()
        res=[]
        for key,value in indegree.items():
            if indegree[key]==0:
                queue.append(key)
        processed=len(queue)
        while queue:
            letter=queue.popleft()
            res.append(letter)
            for neighbor in graph[letter]:
                indegree[neighbor]-=1
                if indegree[neighbor]==0:
                    processed+=1
                    queue.append(neighbor)
        if processed<len(graph):
            return ""
        elif processed==len(graph):
            return "".join(res)
        