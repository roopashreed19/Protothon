from fpdf import FPDF

class ResumePDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'ROOPASHREE D.', ln=True, align='C')
        self.set_font('Arial', '', 10)
        self.cell(0, 5, 'Pre-Final Year Engineering Student | Sahyadri College', ln=True, align='C')
        self.ln(10)

    def section_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 8, title, ln=True, fill=True)
        self.ln(2)

    def body_text(self, text):
        self.set_font('Arial', '', 10)
        # We use .encode('latin-1', 'ignore').decode('latin-1') to prevent encoding crashes
        clean_text = text.encode('latin-1', 'ignore').decode('latin-1')
        self.multi_cell(0, 6, clean_text)
        self.ln(4)


pdf = ResumePDF()
pdf.add_page()


pdf.section_title("TECHNICAL SKILLS")
pdf.body_text("Languages: Python, Java, JavaScript, SQL, C++\n"
              "Web Tech: React.js, Node.js, HTML5, CSS3\n"
              "AI/ML: LLM Integration (Gemini), Machine Learning Algorithms\n"
              "Databases: PostgreSQL, MongoDB, MySQL")


pdf.section_title("PROJECTS")
pdf.set_font('Arial', 'B', 10)
pdf.cell(0, 5, "Alumni Student Engagement Platform (AI-Powered)", ln=True)
pdf.body_text("- Developing an AI competency engine to match students with recruiters.\n"
              "- Integrated Gemini API for automated skill gap analysis.\n"
              "- Built the frontend using React.js for a seamless user experience.")

pdf.set_font('Arial', 'B', 10)
pdf.cell(0, 5, "Forest Fire Spread Detection Framework", ln=True)
pdf.body_text("- Built a predictive framework using Python and Machine Learning.\n"
              "- Analyzed environmental data to improve detection accuracy.")

pdf.set_font('Arial', 'B', 10)
pdf.cell(0, 5, "Sambhram - Event Management App", ln=True) # Changed the dash here
pdf.body_text("- Designed a platform for managing local cultural events in Mangalore.\n"
              "- Implemented database schemas for user registration.")


pdf.section_title("EDUCATION")
pdf.body_text("Bachelor of Engineering (Expected 2027)\n"
              "Sahyadri College of Engineering & Management, Mangaluru")


pdf.output("Sample_Resume.pdf")
print("Successfully generated: Sample_Resume.pdf")