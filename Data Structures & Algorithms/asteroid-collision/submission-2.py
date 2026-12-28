class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st = []
        for a in asteroids:
            alive = True
            while alive and a < 0 and st and st[-1] > 0:
                prev = st[-1]
                alive = prev < -a
                if prev <= -a:
                    st.pop()

            if alive:
                st.append(a)

        return st