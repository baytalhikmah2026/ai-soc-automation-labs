# Stretch solution, Lab 61: a policy for the members' mails

Jonas's team wants an AI to pre-write answers to members' mails. Can it work under the same page? No. Here's why.

| Question | Our SOC draft | Answers to members |
|---|---|---|
| Whom is the text about? | an alert | a person |
| What does the AI have to see? | cleaned fields | the member's mail: name, number, sometimes an illness |
| Who reads the result? | Tomas or Maja | the member, outside the house |
| What happens if it's wrong? | a colleague shakes their head | somebody makes a wrong decision about their pension |

So it needs a page of its own. A good one has at least these points:

- **It may:** suggest a text for the questions on a fixed list (opening hours, forms, change of address).
- **It may never:** say something about the amount, the start or the refusal of a pension, and never send a mail.
- **It sees:** the subject of the request and our approved standard texts. The mail itself only after Jonas has
  checked how the data is protected.
- **Who decides:** the person who signs the mail. They read every word, because it goes out under their name.
- **When we stop:** as soon as one draft contains data of another member.

And one more thing: here, Jonas should be asked **before** the first test. With so many personal texts, he has to
check whether a data protection impact assessment is needed (GDPR, Article 35).
