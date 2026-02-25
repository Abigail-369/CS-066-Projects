import random
"""
option 1: 
I updated the high card game to be essentially a simplified version of war. The game is simulated with two players who each have a deck (hand_1 and hand_2). Each turn, a card is drawn from each deck. The player with the highest card adds both cards to their discard pile. IF their is a tie, the players draw again, and the player with the highest card gets all the cards. When a player runs out of cards in their deck, they shuffle their discard pile to become their new deck. The game ends when one player has all of the cards and they're the winner. 
Here is a short snipet of a few rounds of the game: 
# round 1
hand_1: []
discard_1: [Q♠, 5♠, 3♠, 1♢, 3♡, 2♣, 7♠, 5♢, 9♢, 4♣, 9♣, 2♢, 5♡, 2♠, 8♣, 1♠, 8♡, 4♠, 7♢, 4♡, J♠, 8♠]
hand_2: [3♣, 6♡, 7♡, Q♢, 6♢, K♣, K♠, 7♣, 9♠, J♣, 9♡, 1♣, 1♡, J♢, 8♢, Q♡, 6♣, 10♠, K♡, 6♠, 5♣, 3♢, J♡, 2♡, K♢, Q♣, 10♣, 10♢, 4♢, 10♡]
discard_2: []
discard_1 was shuffled
card 1: 7♠
card 2: 10♡
card 2 was higher
# round 2 
hand_1: [3♡, 8♡, 5♢, 4♣, 9♢, 1♢, 8♣, 2♢, 8♠, 1♠, J♠, 5♠, 2♠, 2♣, Q♠, 3♠, 7♢, 5♡, 9♣, 4♡, 4♠]
discard_1: []
hand_2: [3♣, 6♡, 7♡, Q♢, 6♢, K♣, K♠, 7♣, 9♠, J♣, 9♡, 1♣, 1♡, J♢, 8♢, Q♡, 6♣, 10♠, K♡, 6♠, 5♣, 3♢, J♡, 2♡, K♢, Q♣, 10♣, 10♢, 4♢]
discard_2: [7♠, 10♡]
card 1: 4♠
card 2: 4♢
the cards are equal
card 1: 4♡
card 2: 10♢
card 2 was higher
# round 3
hand_1: [3♡, 8♡, 5♢, 4♣, 9♢, 1♢, 8♣, 2♢, 8♠, 1♠, J♠, 5♠, 2♠, 2♣, Q♠, 3♠, 7♢, 5♡, 9♣]
discard_1: []
hand_2: [3♣, 6♡, 7♡, Q♢, 6♢, K♣, K♠, 7♣, 9♠, J♣, 9♡, 1♣, 1♡, J♢, 8♢, Q♡, 6♣, 10♠, K♡, 6♠, 5♣, 3♢, J♡, 2♡, K♢, Q♣, 10♣]
discard_2: [7♠, 10♡, 4♠, 4♢, 4♡, 10♢]
card 1: 9♣
card 2: 10♣
card 2 was higher
hand_1: [3♡, 8♡, 5♢, 4♣, 9♢, 1♢, 8♣, 2♢, 8♠, 1♠, J♠, 5♠, 2♠, 2♣, Q♠, 3♠, 7♢, 5♡]
discard_1: []
# start of round 4
hand_2: [3♣, 6♡, 7♡, Q♢, 6♢, K♣, K♠, 7♣, 9♠, J♣, 9♡, 1♣, 1♡, J♢, 8♢, Q♡, 6♣, 10♠, K♡, 6♠, 5♣, 3♢, J♡, 2♡, K♢, Q♣]
discard_2: [7♠, 10♡, 4♠, 4♢, 4♡, 10♢, 9♣, 10♣]
"""

class PlayingCard:
    """
    Playing cards have two attributes: a value, and a suit
    methods: 
    __init__
    __repr__
    __lt__
    __eq__
    face

    """

    def __init__(self,v,s):
        """
        assigns the cards attributes upon initialization
        """
        self.__value = v
        self.__suit = s

    def __repr__(self):
        """
        provides a string representation for a playing card: value + suit ex "10♡"
        """
        return str(self.face())+str(self.__suit)


    def __lt__(self, other):
        """
        description: overwrites the less than opperator for playing card objects
        params: other: a playing card to compare with 
        returns: returns true if the value of self is < the value of other, returns false if the value of self > the value of other
        """
        if self.__value < other.__value:
            return True
        else:
            return False
        
    def __eq__(self, other): 
        """
        description: overwrites the == opperator for playing card objects
        params: other - a playing card that is being compared to self
        returns: True if the values of self and other are equal, False if the values of self and other are NOT equal
        """
        if self.__value == other.__value: 
            return True
        else: 
            return False
        
    def face(self):
        """
        converts card values into playing card types (ex value of 11 is a jack), assumes A is highest card value 
        """
        if self.__value == 11:
            return "J"
        elif self.__value == 12: 
            return "Q"
        elif self.__value == 13: 
            return "K"
        elif self.__value == 14: 
            return "A"
        else: 
            return self.__value

class Deck:
    """
    A deck takes in no parameters and contains a list of playingCard objects (__card_list)
    methods: 
    __init__
    __repr__
    put_on_top
    put_on_bottom
    remove_from_top
    is_empty 
    shuffle 
    default_fill
    deal
    """

    def __init__(self):
        """
        creates a list (__card_list) upon instatiating a Deck object 
        """
        self.__card_list = []  #the deck will be initially empty 
        
    def __repr__(self): 
        """
        returns a string representation for a Deck object - the same representation as a list
        """
        return str(self.__card_list)

    def put_on_top(self,card):
        """
        takes a playingCard object and adds it to the end of self.__card_list
        """
        self.__card_list.append(card)

    def put_on_bottom(self, cards): 
        """
        takes a list of playingCard objects and adds it to the start of self.__card_list 
        (note: honestly could/should probably be changed to extend card_list as it's current use doesn't require the objects to be added to the beginning of the list, but I couldn't be bothered refactoring/renaming)
        """
        for card in cards: 
            self.__card_list.insert(0, card)

    def remove_from_top(self):
        """
        removes the top(last) playingCard from __card_list, and returns it
        """
        if len(self.__card_list) == 0:
            raise Exception("This deck has no cards left.")
        else:
            return self.__card_list.pop()
        
    def is_empty(self): 
        """
        returns true if the card_list is empty and false if the card_list is not empty 
        """
        return len(self.__card_list) == 0
        
    def shuffle(self): 
        """
        shuffles the indices of the cards in card_list so they are in a random order
        """
        return random.shuffle(self.__card_list)
    
    def default_fill(self): 
        """
        fills the deck with all the cards in a standard 52 card deck
        """
        suit_list = ["♣", "♡", "♠", "♢"]
        
        for suit in suit_list: 
            for value in range(1, 14):
                new_card = PlayingCard(value, suit)
                self.put_on_top(new_card)
        
    def deal(self):
        """
        splits the deck into two new decks (hand_1 and hand_2) with an equal number of cards (if there's an even number of cards in the deck), returns the new decks created as a tuple 
        """
        if self.is_empty():
            raise Exception("This deck is empty")
        else: 
            hand_1 = Deck()
            hand_2 = Deck()

            deck_split = len(self.__card_list) // 2
            
            for i in range(deck_split): 
                hand_1.put_on_top(self.__card_list[i])
                hand_2.put_on_top(self.__card_list[deck_split + i])
            if len(self.__card_list)  %2 == 1: 
                hand_1.put_on_top(self.__card_list[-1])

            return hand_1, hand_2
        
   
class Game: 
    """
    contains all the methods needed to simulate playing a simple game of war 
    Instance Variables: 
    hand_1 - a deck object - player 1's deck of cards
    hand_2 - a deck object - player 2's deck of cards 
    discard_1 - a list of playing cards- player 1's discard pile - where all the cards they win are stored 
    discard_2 - a list of playing cards- player 2's discard pile - where all the cards they win are stored 
    card_1 - a playing card object - the most recent card that player 1 drew - starts at an arbitrary value + suit
    card_1 - a playing card object - the most recent card that player 2 drew - starts at an arbitrary value + suit
    winning_cards - a list of playing cards- contains the cards the both players drew and are up for grabs
    methods: 
    start_game()
    __out_of_cards()
    __shuffle_discard()
    __draw_cards()
    __compare_cards()
    take_turn()
    is_won()
    """
    
    def __init__(self): 
        """
        constructor: sets instance variable upon instantiation
        """
        self.hand_1 = Deck()
        self.hand_2 = Deck()
        self.discard_1 = []
        self.discard_2 = []
        self.card_1 = PlayingCard(0, 0)
        self.card_2 = PlayingCard(0, 0)
        self.winning_cards = []

    def start_game(self, deck): 
        """
        takes in a Deck() object
        set up for a new game - shuffles the given deck object and seperates it into 2 hands (hand_1 and hand_2)
        """
        print("a new game was started") 
        if not deck.is_empty(): 
            deck.shuffle()
            hands = my_deck.deal()
            self.hand_1, self.hand_2 = hands

    def __out_of_cards(self): 
        """
        returns true if either hand_! or hand_2 is out of cards
        """
        if self.hand_1.is_empty() or self.hand_2.is_empty(): 
            return True 
        else: 
            return False
        
    def __shuffle_discard(self): 
        """
        for each player, as long as their discard pile isn't empty, if there are no more cards in their hand their discard pile is shuffled and becomes their nnew hand 
        """
        if self.discard_1 != 0: 
            if self.hand_1.is_empty(): 
                print("discard_1 was shuffled")
                self.hand_1.put_on_bottom(self.discard_1)
                self.discard_1.clear()
                self.hand_1.shuffle()

        if self.discard_2 != 0: 
            if self.hand_2.is_empty(): 
                print("discard_2 was shuffled")
                self.hand_2.put_on_bottom(self.discard_2)
                self.discard_2.clear()
                self.hand_2.shuffle()

    def __draw_cards(self): 
        """
        First checks to ensure that neither of the decks are out of cards
        Then draws a cards from the top of each hand, and appends the cards to the winning_cards list
        returns the cards drawn (card_1 and card_2)
        """
        if self.__out_of_cards(): 
            self.__shuffle_discard()

        self.card_1 = self.hand_1.remove_from_top()
        print("card 1: " + str(self.card_1))
        self.card_2 = self.hand_2.remove_from_top()
        print("card 2: " + str(self.card_2))
        self.winning_cards.append(self.card_1)
        self.winning_cards.append(self.card_2)
        return self.card_1, self.card_2

    def __compare_cards(self): 
        """
        logic to determine which player won the round
        if the cards are equal then the draw_cards method is called - the players draw more cards 
        The player with the higher card adds the winning_cards to their discard pile 
        """
        while self.card_1 == self.card_2: 
            print("the cards are equal")
            self.__draw_cards()

        if self.card_1 > self.card_2: 
            self.discard_1.extend(self.winning_cards)
            self.winning_cards.clear()
            print("card 1 was bigger")

        elif self.card_1 < self.card_2: 
            self.discard_2.extend(self.winning_cards)
            self.winning_cards.clear()
            print("card 2 was higher")
            
    def take_turn(self):
        """
        combines the __draw_cards() method and __compare_cards() method into one single turn
        """
        print("hand_1: " + str(self.hand_1))
        print("discard_1: " + str(self.discard_1))
        print("hand_2: " + str(self.hand_2))
        print("discard_2: " + str(self.discard_2))
        self.__draw_cards()
        self.__compare_cards()

        
    def is_won(self): 
        """
        determines if the game is won - if a player's hand and discard pile are both empty than they lose, if both players still have cards then the game isn't won yet
        """
        if self.hand_1.is_empty() and len(self.discard_1) == 0: 
            return "Player 2 won!"
        elif self.hand_2.is_empty() and len(self.discard_2) == 0: 
            return "Player 1 won!"
        else: 
            return False 
             

my_deck = Deck()
my_deck.default_fill()

my_game = Game()
my_game.start_game(my_deck)

while not my_game.is_won(): 
    my_game.take_turn()

print(my_game.is_won())

