from sklearn.feature_extraction.text import Tfidreactorizer
from sklearn.metrices.pairwise import cosine_similarity
sentence=[
    "I like ML",
    "I like ML"
]
a=T.fidfvectorizer()
b=a.fit_transform(sentences)
output=cosine_similarity score(b[0],b[1])
print("similarity score:",output)
