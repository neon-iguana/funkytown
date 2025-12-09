import cv2
import time
import sys





class Event:
    def __init__(self,name,text,image,timed = None,input = "Choose: ",choices = []):
        self.ending = False
        self.image = cv2.imread(image)
        self.name = name
        self.timed = timed
        self.done = False
        self.input = input
        self.text = text
        for choice in choices:
            assert isinstance(choice,Event)
        self.choices = list(choices)
        if len(self.choices) == 0:
            self.ending = True

    def occur(self):
        if (self.input == None) and (self.timed == None) and (self.image != None):
            cv2.imshow(self.name,self.image)
            cv2.moveWindow(self.name,300,0)
            for line in self.text:
                gradtext(line)
            cv2.waitKey(0)
            cv2.destroyAllWindows
            self.done = True
            return self.choices[0]
        
        elif (self.input == None) and (self.timed != None) and (self.image != None):
            jext = ",".join(self.text)
            countdown = (100 + 70 * len(jext)) + self.timed
            cv2.imshow(self.name,self.image)
            cv2.moveWindow(self.name,300,0)
            cv2.waitKey(countdown)
            for line in self.text:
                gradtext(line)
            cv2.destroyAllWindows
            self.done = True
            return self.choices[0]
        
        elif (self.input != None) and (self.timed == None) and (self.image != None):
            cv2.imshow(self.name,self.image)
            cv2.moveWindow(self.name,300,0)
            next = None
            while self.done != True:
                cv2.waitKey(1)
                for line in self.text:
                    gradtext(line)
                answer = input(f"{self.input}")
                if answer not in [str(x) for x in range(1,1 + len(self.choices))]:
                    print("Not an option.")
                else:
                    self.done = True
                    next = self.choices[int(answer)-1]
                    cv2.destroyAllWindows 
            cv2.destroyAllWindows 
            self.done = True
            return next
        

        elif not (self.input and self.input and self.image) is None:
            next = self.choices[0]
            jext = ",".join(self.text)
            countdown = ((100) + (70 * len(jext)) + (1000 * self.timed))
            displaydur = countdown / 1000
            startime = time.time()
            while True:
                cv2.imshow(self.name,self.image)
                cv2.moveWindow(self.name,300,0)
                for line in self.text:
                    gradtext(line)
                answer = input(f"{self.input}")
                if answer not in [str(x) for x in range(1,1 + len(self.choices))]:
                    print("Not an option.")
                elif answer in [str(x) for x in range(1,1 + len(self.choices))]:
                    self.done = True
                    next = self.choices[int(answer)-1]
                    cv2.destroyAllWindows
                    break
                elapsed_time = time.time() - startime
                remainingtimems = int((displaydur - elapsed_time) * 1000)
                if remainingtimems > 0:
                    key = cv2.waitKey(remainingtimems) & 0xFF
                else:
                    break
            cv2.destroyAllWindows
            self.done = True
            return next



            


        
        elif (self.image is None):
            for line in self.text:
                gradtext(line)
            self.done = True
            return self.choices[0]




start = Event("Start",None,None,None,None,[])


baby2 = Event("baby2",["Well done!",
                "That's basically it!",
                "The GUI is really lacking and so is basically everything"
                "Anways, enjoy the ride..."],None,None,None,[start])       

baby = Event("baby",["Hi I'm John Tutorial!",
                     "This 'game' is horribly made!",
                     "Please move this terminal into the bottom left corner",
                     "Keep it visible,but try to keep the center of your screen clear,",
                     "as that's where the images will pop up!",
                     "The way you play this game is by entering a number or other input specified in the instance",
                     "let's try it!"],"imgs/tutorialbuddy.png",1,"Choose: ",[baby2])










def gradtext(text,timing = 0.07):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(timing)
    print()




def main():
    title = cv2.imread("imgs/title.png")
    cv2.imshow("Title",title)
    cv2.moveWindow("Title",300,0)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    Event.occur(baby)
    Event.occur(baby2)
 

if __name__ == "__main__":
    main()

