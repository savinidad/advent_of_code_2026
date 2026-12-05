class Farming():
    def __init__(self):
        self.ab_map = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

    # Calculate distance based upon path stops
    # roygbvroygbv... plus a stop list such as bvrog...
    # two layers:  one method calculates any pair of stops, distance tween
    # top method traverses list of stops and adds up segments
    def day2(self):
        from puzzle_input import day2
        # stops = input("what are your stops:").strip()
        print(f"Distance for day2.1 is {self.dist_stops(day2)}")

    def dist_stops(self, stops):
        dist = 0
        frm = 'r'
        for to in stops:
            dist += self.dist_ab(frm, to)
            frm = to
        return dist

    def dist_ab(self, a, b):
        d0 = self.ab_map[b] - self.ab_map[a] 
        return (d0 if d0 > 0 else d0 + 6)


    def hi(self):
        print("hi dad")


# Main
if __name__ == "__main__":
    f = Farming()
    f.day2()