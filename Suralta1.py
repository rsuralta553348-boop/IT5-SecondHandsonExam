class FlamesGame:
    def __init__(self, name1, name2):
        self.name1 = name1.lower().replace(" ", "")
        self.name2 = name2.lower().replace(" ", "")

    def compute(self):
        count = self.get_remaining_letters_count()
        

        if count == 0:
            return "Not compatible! Single forever </3"
        
        flames = ["F", "L", "A", "M", "E", "S"]
        index = 0

        while len(flames) > 1:
            index = (index + count - 1) % len(flames)
            flames.pop(index)

        return self.get_relationship(flames[0])
        
    def get_remaining_letters_count(self):
        name1_list = list(self.name1)
        name2_list = list(self.name2)

        for char in self.name1:
            if char in name2_list:
                name1_list.remove(char)
                name2_list.remove(char)

        return len(name1_list) + len(name2_list)
    
    def get_relationship(self, letter):
        mapping = {
            "F": "Friendship",
            "L": "Love",
            "A": "Affection",
            "M": "Marriage",
            "E": "Enemy",
            "S": "Sibling"
        }
        return mapping.get(letter, "Unknown")


if __name__ == "__main__":

    name1 = input("Enter Your name: ")
    name2 = input("Enter Partner's name: ")

    print


    game = FlamesGame(name1, name2)
    print("Result:", game.compute())