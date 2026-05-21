import random
import math
class Guesser:
    def __init__(self, lower_bound, upper_bound):
        self.comp_guess=random.randint(lower_bound,upper_bound)
        self.lower_bound=lower_bound
        self.upper_bound=upper_bound
        self.rounds=0

    def no_of_guesses(self,rounds=0):
        gap=self.upper_bound-self.lower_bound
        rounds=round(math.log(gap + 1, 2))
        print(f"you have {rounds} number of guesses")
        return rounds
    
    def __hint1_larger_smaller(self,user_guess):
        if user_guess>self.comp_guess:
            return "Your guess is larger than the secret number"
        else:
            return "Your guess is lower than the secret number"
        
    def __hint2_parity(self):
        if self.comp_guess%2==0:
            return "the secret number is an even number"
        else: 
            return "the secret number is an odd number"
    def __hint3_factor_multiple(self,user_guess):
        if user_guess==0:
            return "no factor or multiple hint available"
        if user_guess % self.comp_guess == 0:
            return "Your number is a factor of the secret number"
        if self.comp_guess % user_guess == 0:
            return "Your number is a multiple of the secret number"
        return "Your number has no factor or multiple relationship with the secret number"
    def get_hints(self, user_guess):
        hints=[
            self.__hint1_larger_smaller(user_guess),
            self.__hint2_parity(),
            self.__hint3_factor_multiple(user_guess)
        ]
        return hints
    def play(self):
        print(f"I'm thinking of a number between {self.lower_bound} and {self.upper_bound}")
        max_attempts = self.no_of_guesses()
        while True:
            try:
                user_guess=int(input("Take a guess of a number: \t"))
            except ValueError:
                print("please enter a valid number")
                continue
            self.rounds+=1
            if self.rounds>=max_attempts:
                print("you have exhausted all you attempts. Game over")
                break

            if user_guess == self.comp_guess:
                print(f"correct! you gusses it in {self.rounds} attempts.")
                break
            print("\n here are your 3 hints: \t:")
            for h in self.get_hints(user_guess):
                print("-", h)
            print()

def main():
    print("Welcome to the number Guessing game")
    
    low=int(input("enter the lower limit \t"))
    high=int(input("enter the upper limit \t"))
    game=Guesser(low,high)
    game.play()

main ()