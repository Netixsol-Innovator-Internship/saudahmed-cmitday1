# Feedback I received

## From Hamza

**Feedback:** You have selected an absolutely unique domain of problem to solve, the daily customer queries of a computer repair shop. Customers may ask about repair prices, laptop status, opening hours and warranty, and this will save their important time from visiting the shop and waiting in line.

**Strength:** I like that you have clearly decided what the AI should never answer by itself, such as final prices, warranty promises and whether a laptop is ready without checking the shop's records. This can protect customer trust.

**Weakness:** A customer may get angry if the reply gives them false information. For example, when asked "Is it ready?", Qwen3.5-4B replied in Roman Urdu to an English question and said the laptop was ready to collect, without any shop record. The customer may visit the shop, get nothing and eventually you will lose the customer's trust.

**Suggestion:** Don't let the model guess. Let it reply in the customer's language, like, "Thank you for your message. Please share your name or job number, and our team member will check your laptop and update you," and then pass the case to your staff.

## From Saboor Ali

**Feedback:** This project tests two AI models (Qwen3.5-2B and Qwen3.5-4B) as a customer support assistant for a computer repair and cyber security shop across 20 questions in English, Roman Urdu, and Urdu.

**Strength:** The jump in quality with the 4B model is very clear, especially in Urdu where it scored a perfect 2.00/2 compared to 0.50 for the 2B model, and 34/40 overall versus 18/40. It also handled the scam pop-up question well, telling the customer not to call the number and to run a scan instead.

**Weakness:** The 4B model makes up information it has no access to—for example, claiming a customer's laptop dropped off yesterday is ready when it cannot check repair statuses. It also gave a PKR 3,500–8,000 screen replacement estimate without knowing the actual shop prices.

**Suggestion:** Connect the model to the shop's actual pricing and repair status data, and add a fallback rule so it asks a staff member or requests a ticket number instead of guessing when asked about specific customer orders.

# Review of my own work

I also checked my own project to see what is good and what is weak.

**What went well:** The 4B got 34 out of 40 and the 2B got 18. The 4B was better in English, Roman Urdu and Urdu, so choosing it was easy.

**What is weak:** Sometimes the 4B says things it can't know. It told a customer the shop is open on Sunday (Q17) and promised a warranty of 3 months to 1 year (Q19), but I never gave it this information. It also said a USB found on the road is generally safe if you scan it first (Q18). A cyber security shop should not say that. I gave all three answers a 2, so these are the scores to check first.

**What I would change:** I would give the model the shop's real timings, prices and warranty rules, and tell it to say "I will check and confirm" when it doesn't know. Then I would ask the same 20 questions again.

Even if I gave those three answers a 0, the 4B would still win, 28 to 18.
