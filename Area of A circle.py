import math
def main() -> None:

        answer: float = float()
        radius: float = float(input())
        if radius >= 1000:
                print("Number to high")
        else:
                answer = math .pi * (radius ** 2)
                print(answer)
   
if __name__  := "__main__":
        main()