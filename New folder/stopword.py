from nltk.corpus import stopwords
from nlkt.tokenize import wordpunct_tokenize
text="what is AI?"
a=word_tokenize(text)
b=set(stopwords.worlds('english'))
c=[]
for i in a:
    if i.lower() not in b:
        c.append(i)
        print(c)