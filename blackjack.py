import random
class Card:
     def __init__ (self, suits, ranks):
          self.suit= suits
          self.rank= ranks
     def __str__ (self): #this method will print out the card that has been created
          return f"{self.rank['rank']} of {self.suit}" #when working d strings, qoutes inside of the f string double qoutes need to be single qoutes
          
class Deck:
    def __init__(self):
        suits = ["Hearts", "Spades", "Clubs", "Diamonds"]
        ranks = [
                {"rank": "2" , "value" : 2},
                {"rank": "3" , "value" : 3},
                {"rank": "4" , "value" : 4},
                {"rank": "5" , "value" : 5},
                {"rank": "6" , "value" : 6},
                {"rank": "7" , "value" : 7},
                {"rank": "8" , "value" : 8},
                {"rank": "9" , "value" : 9},
                {"rank": "10" , "value" : 10},
                {"rank": "J" , "value" : 10},
                {"rank": "Q" , "value" : 10},
                {"rank": "K" , "value" : 10},
                {"rank": "A" , "value" : 11}

            ]
        self.cards = []
        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit,rank))
    
    def shuffle(self):
            if len(self.cards) ==1:
                    return self.cards
            else:
                random.shuffle(self.cards) #.shuffle randomly organizes a list

    def deal(self, number):
            cards_dealt = []
            for n in range(number): #range(n) tells the for loop to iterate only n amount of times
                card= self.cards.pop()
                cards_dealt.append(card)
                if len(self.cards) ==0:
                    print("there are no more cards to deal")
            return cards_dealt

class Hand:
     def __init__(self,dealer = False):
          self.cards=[]            
          self.value=0
          self.dealer = dealer
     def add_card(self, card_list):
          self.cards.extend(card_list)
     def calculate_value(self):
          self.value=0
          has_ace = False
          aces=0
          for card in self.cards:
                    card.value = int(card.rank["value"])
                    self.value = self.value + card.value
                    if card.rank["rank"] == "A":
                         has_ace = True
                         aces = aces+1
                    while aces>0 and self.value>21:
                         self.value = self.value-10
                         aces=aces-1

     def get_value(self):
         self.calculate_value()
         return self.value         

     def is_blackjack(self):
          is_blackjack = False
          if self.get_value() == 21:
               is_blackjack ==True
          
          return is_blackjack     
     
     def display(self, show_dealer_cards= False):
          
          print(f'''{"Dealers" if self.dealer else "Your"} Hand: ''') #Using triple qoutes surround the string allows you to use single and double qoutes in the f string
          for index, cards in enumerate(self.cards): #we are using enumerate as we can tell what index we are on. The first cards should be hidden if it the dealer
               if index == 0 and self.dealer and show_dealer_cards == False and self.is_blackjack() == False:
                    print("Hidden")
               else:
                    print(cards)
        
          if not self.dealer:
               print("Value:", self.get_value())

          print()
class Game():
     def play(self):
          game_number = 0
          games_to_play = 0

          while games_to_play <= 0:
            try:
                games_to_play = int(input("How many games do you want to play?"))
            except:
                print("Please enter a number")
          while game_number < games_to_play:
               game_number = game_number +1
               deck = Deck()
               deck.shuffle()
               player_hand = Hand()
               dealer_hand = Hand(dealer=True)
               for i in range(2):
                    player_hand.add_card(deck.deal(1))
                    dealer_hand.add_card(deck.deal(1))
                
               print()
               print("*" *30) #the *30 tells the program to print the string 30 times
               print("Current game number", game_number, "of", games_to_play)
               print("*" * 30)
               player_hand.display()
               dealer_hand.display()
               if self.check_winner(player_hand, dealer_hand):
                continue
               
               choice = ""
               while(player_hand.get_value()<21 and dealer_hand.get_value()<21): #choice not in checks if the choice value is not the values in the list
                    choice = input("Please choose 'Hit' or 'Stand'").lower() #.lower is used to convert user input to lower case 
                    print()
                    while (choice not in ["s", "stand", "h", "hit"]):
                         print("Please enter a valid input. Choices are: 'Hit', 'h', 'Stand', and 's'")
                         print()
                         choice = input("Please choose 'Hit' or 'Stand'").lower() 
                    if choice in ["hit","h"]:
                         player_hand.add_card(deck.deal(1))
                         player_hand.display()
                         dealer_hand.display()
     
                    if choice in ["stand", "s"]:  
                         player_hand.display()   
                         self.check_winner(player_hand, dealer_hand)
                         break
               
               player_hand_value = player_hand.get_value()
               dealer_hand_value = dealer_hand.get_value()

               while dealer_hand_value <17:
                    dealer_hand.add_card(deck.deal(1))
                    dealer_hand_value = dealer_hand.get_value()
                    
               dealer_hand.display(show_dealer_cards=True)     
               
               if self.check_winner(player_hand, dealer_hand):
                  continue
               
               print("Final results: ")
               print("Your hand: ", player_hand_value)
               print("Dealer's hand: ", dealer_hand_value)

               self.check_winner(player_hand, dealer_hand, True)
          
          print("\nThanks for playing")
          print()
          

     def check_winner(self, player_hand, dealer_hand, game_over=False):
        if game_over == False:
            if player_hand.get_value()>21:
                print("Busted! Dealer Wins")
                return True
            elif dealer_hand.get_value()>21:
                print("Dealer Busted! You Win!")
                return True
            elif dealer_hand.get_value()==21 and player_hand.get_value() ==21:
                print("Both players got Blackjack")
                return True
            elif player_hand.get_value() == 21:
                print("You got Blackjack")
                return True
            elif dealer_hand.get_value() == 21:
                print("Dealer got Blackjack")
                return True
        else:
            if player_hand.get_value() > dealer_hand.get_value():
                    print("You beat the dealer")
                    return True
            elif player_hand.get_value() == dealer_hand.get_value():
                    print("You tied with the dealer")
                    return True
            else:
                    print("Dealer Wins")
                    return True
        return False
g = Game()
g.play()

#game isn't fully finished. instructor didn't accomodate for hitting or standing more than once. need to add that into the play() method