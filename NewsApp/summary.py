import heapq
import re
import nltk

article_text = '''Apple is reportedly handing out raises to many of its retail employees in the US. According to Bloomberg, the company has increased the pay of some of its retail workers, including sales staff, Genius Bar support personnel and senior hourly workers, by as much as 10 percent. 
The exact number depends on the store where each employee works and their specific role. According to the outlet, the hikes don’t apply to all employees, and some have only seen their compensation increase by about two percent.

The pay hikes come in the same week Apple reportedly expanded benefits for all of its US retail employees.
 Per Bloomberg, the company will offer both full-time and part-time staff at all of its 270 stores nationwide increased sick days, paid parental leave and more starting April 4th. 
 The moves are a response to a tight labor market. Like many other businesses, Apple has struggled to recruit and retain hourly workers during the pandemic. Staffing shortages due to COVID-19 exposures and infections have led to multiple store closures in recent months. Retail staff have also complained of poor working conditions that involve low pay and stressful workloads.
 Over the same time period, Apple has recorded multiple record-breaking fiscal quarters.'''

#article_text = re.sub(r'[[0-9]*]', ' ', article_text)
article_text = re.sub(r'\s+', ' ', article_text)

formatted_article_text = re.sub('[^a-zA-Z]', ' ', article_text )
formatted_article_text = re.sub(r'\s+', ' ', formatted_article_text)

sentence_list = nltk.sent_tokenize(article_text)

stopwords = nltk.corpus.stopwords.words('english')
word_frequencies = {}
for word in nltk.word_tokenize(formatted_article_text):
    if word not in stopwords:
        if word not in word_frequencies.keys():
            word_frequencies[word] = 1
        else:
            word_frequencies[word] += 1

maximum_frequncy = max(word_frequencies.values())
for word in word_frequencies.keys():
    word_frequencies[word] = (word_frequencies[word]/maximum_frequncy)

sentence_scores = {}
for sent in sentence_list:
    for word in nltk.word_tokenize(sent.lower()):
        if word in word_frequencies.keys():
            if len(sent.split(' ')) < 30:
                if sent not in sentence_scores.keys():
                    sentence_scores[sent] = word_frequencies[word]
                else:
                    sentence_scores[sent] += word_frequencies[word]

summary_sentences = heapq.nlargest(7, sentence_scores, key=sentence_scores.get)
summary = ' '.join(summary_sentences)
print(summary)