class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        while len(asteroids) > 0:
            if len(stack) == 0:
                stack.append(asteroids.pop())
                continue
            
            
            if asteroids[-1] > 0 and stack[-1] < 0:
                # collide
                if abs(asteroids[-1]) == abs(stack[-1]):
                    stack.pop()
                    asteroids.pop()
                elif abs(asteroids[-1]) > abs(stack[-1]):
                    stack.pop()
                    ele = asteroids.pop()
                    asteroids.append(ele)
                elif abs(asteroids[-1]) < abs(stack[-1]):
                    asteroids.pop()
            else:
                stack.append(asteroids.pop())
        
        return stack[::-1]



        