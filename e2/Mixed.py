class Mixed():

    @staticmethod
    def fix_mix(file):


        with open(file,"r") as f:
            for index,line in enumerate(f):

                if index % 2 == 0:

                    with open("story_1.txt","a") as s1:
                        s1.write(line)

                elif index % 2 == 1:

                    with open("story_2.txt","a") as s1:
                        s1.write(line)
