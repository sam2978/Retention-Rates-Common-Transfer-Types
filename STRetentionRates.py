import streamlit as st
import matplotlib.pyplot as plt

gradient_bg = """
<style>
/* Full page background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #301934 0%, #0D0D3B 100%);
    min-height: 100vh;
}
</style>
"""
st.markdown(gradient_bg, unsafe_allow_html=True)

st.title("Retention Rates at Whitefield Academy (9-12th)")
st.markdown("An analysis on the changes in High School class sizes, percentage differences, and the most common types of schools that students transfer to.")

eightheleventh = (15, 17, 14, 11)
x1 = (8,9,10,11)
x2 = (9,10,11,12)
ninthtwelth = (11, 16, 13, 10) #3rd is actually 14 but not counting gained students

#8-11th students
st.header("Number of Students (2024-2025)")
st.markdown("This data covers the 8th graders through 11th graders from the previous year, then comparing it to the data of those same classes in the current year.")
fig1, ax1 = plt.subplots(figsize=(12,6))
ax1.bar(x1, eightheleventh, color="blue")
ax1.set_xticks(x1)
ax1.set_xticklabels(x1)
ax1.set_title("8th-11th Grade Population (2024-2025)")
ax1.set_ylabel("# of Students")
ax1.set_xlabel("Grade")
ax1.legend()
st.pyplot(fig1)
st.markdown("The class sizes were 15, 17, 14, 11.")
st.markdown("The average class size between these is right around 14 (14.25)")

#9-12th students
st.divider()
st.header("Number of Students (2025-2026)")
st.markdown("This data covers the 9th-12th graders of the current day.")
fig2, ax2 = plt.subplots(figsize=(12,6))
ax2.bar(x2, ninthtwelth, color="purple")
ax2.set_xticks(x2)
ax2.set_xticklabels(x2)
ax2.set_title("9th-12th Grade Population (2025-2026)")
ax2.set_ylabel("# of Students")
ax2.set_xlabel("Grade")
ax2.legend()
st.pyplot(fig2)
st.markdown("The class sizes were 11, 16, 13, 10.")
st.markdown("The class with 13 actually has 14 as of today since it gained a new student, but it is an outlier in this regard so I have left that out to only track retention")
st.markdown("The average class size between these is 12.5 (about a 12% decrease)")

st.markdown("")
st.markdown("")
st.markdown("**The total decrease in student body was 7**.")
st.markdown("")
st.markdown("")

#percentage change
st.divider()
st.header("Percentage Decrease in # of Students (Lower is better)")
fig3, ax3 = plt.subplots(figsize=(12,6))

#calculated with new-original/original * 100
decreasepercent = (26.66, 5.88, 7.14, 9.09)
ax3.bar(x2, decreasepercent, color="red")
ax3.set_xticks(x2)
ax3.set_xticklabels(x2)
ax3.set_title("Change in Student Body")
ax3.set_ylabel("Percentage Decrease")
ax3.set_xlabel("Grade")
ax3.legend()
st.pyplot(fig3)

st.markdown("This years retention results were rather unexpected.")
st.markdown("")
st.markdown("")
st.markdown("**To start off, the current 9th grade class had a staggering change of -26.66%**")
st.markdown("This isn't extremely uncommon at our school, but there usually tends to be some new students to replace the ones that left, but that is not the case this year.")
st.markdown("")
st.markdown("**Other than that, the changes were not too significant. 5.88%, 7.14%, and 9.09%**")
st.markdown("The 9.09% decrease for the current senior class is a bit unusual since most people tend to just stay since theres only 1 year left, but I will talk about where they went more in one of the next sections.")
st.markdown("")

#common school types that people went to in past
st.divider()
st.header("Common Types of Schools that students transfer to (Historically)")
st.markdown("")
st.markdown("")
st.markdown("Since we are a small private school, we tend to attract people who like this style of learning.")
st.markdown("So generally, the most common type of school that people transfer to tends to be private Christian schools.")
st.markdown("However, they are often much larger schools, and in some cases are gender specific.")
st.markdown("Popular examples of this are Rockhurst, Sion, Saint James, and Summit Christian Academy.")
st.markdown("")
st.markdown("It's not uncommon for people to go to a public school after Whitefield, but its certainly not as prominent.")
st.markdown("")
st.markdown("")

#common school types that this group went to
st.divider()
st.header("Types of Schools that Students Transferred to (Current Year)")

x4 = ("Private Christian School", "Public School", "Community College (GED)")
y4 = (4, 1, 2)

fig4, ax4 = plt.subplots(figsize=(12,6))
ax4.bar(x4, y4, color="green")
ax4.set_xticks(x4)
ax4.set_xticklabels(x4)
ax4.set_title("Types of Schools transferred to")
ax4.set_ylabel("# of Students")
ax4.set_xlabel("Type")
ax4.legend()
st.pyplot(fig4)

st.markdown("")
st.markdown("")
st.markdown("**The results here seem to generally coincide with what I said earlier.**")
st.markdown("3 People transferred into a single-gender private school and 1 into a regular private school, showing a correlation with Whitefield families wanting to continue with private education.")
st.markdown("")
st.markdown("")
st.markdown("**However, this year had an unexpected increase of students transferring into community college in order to finish high school faster.**")
st.markdown("")
st.markdown("")
st.markdown("I don't have any data to prove it, but I would assume that this has to do with the decrease of assumed value that school offers in the current age.")
st.markdown("Since people seem to agree more and more often that college is unnecessary now, I would assume the same idea would trickle down into high school")
st.markdown("")
st.markdown("")

#conclusion
st.divider()
st.header("Conclusion")
st.markdown("")
st.markdown("The 2024-2025 into 2025-2026 school year retention rates were a bit more varied than usual.")
st.markdown("For starters, every high school class lost **at least 1 person, even the senior class.**")
st.markdown("And in proportion to other years, the number of students who transferred into community college was much greater.")
st.markdown("")
st.markdown("")
st.markdown("But yet, certain principles seem to remain true.")
st.markdown("If you came to Whitefield **you probably liked the idea of a private Christian school**, and so you are more likely to transfer to another one.")
st.markdown("The greatest decrease also came from the class **going into 9th grade**, which is typical for previous years.")
st.markdown("My class lost nearly **half** of its students from 8th grade going into 9th, so the difference isn't actually too unexpected.")
