# report_generator.py

from fpdf import FPDF
import datetime
import os

class PDF(FPDcustom dp class ofrn naloo ooad design sidfteF):
    """Custom DF class for a professional-looking report."""
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Patient Risk Profiling Report', 0, 1, 'C')
        self.line(10, 20, 200, 20)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 6, title, 0, 1, 'L')
        self.ln(2)

    def chapter_body(self, inputs, result, probability):
        self.set_font('Arial', '', 10)
        
        # Patient Details Table
        self.chapter_title("Patient Metrics")
        self.set_fill_color(200, 220, 255) 

        # Header Row
        self.set_font('Arial', 'B', 10)
        self.cell(60, 7, 'Parameter', 1, 0, 'C', 1)
        self.cell(60, 7, 'Value', 1, 1, 'C', 1)

        # Data Rows
        self.set_font('Arial', '', 10)
        for key, val in inputs.items():
            display_key = key.replace('_', ' ').title()
            if key == "gender":
                display_val = "Male (1)" if val == 1 else "Female (0)"
            elif key == "smoking":
                display_val = "Yes (1)" if val == 1 else "No (0)"
            else:
                display_val = str(val)
                
            self.cell(60, 6, display_key, 1, 0, 'L')
            self.cell(60, 6, display_val, 1, 1, 'C')

        self.ln(5)

        # Risk Summary
        self.chapter_title("Risk Assessment Summary")
        self.set_font('Arial', 'B', 14)

        if result == "High Risk":
            self.set_text_color(255, 0, 0) # Red
        else:
            self.set_text_color(0, 128, 0) # Green

        self.cell(0, 10, f"PREDICTED RISK LEVEL: {result}".upper(), 0, 1, 'C')
        self.set_text_color(0, 0, 0) # Black

        self.set_font('Arial', '', 10)
        self.cell(0, 5, f"Confidence Score (High Risk Probability): {probability*100:.2f}%", 0, 1, 'C')
        self.ln(5)
        
        # Recommendation
        self.chapter_title("Clinical Recommendation")
        self.set_font('Arial', '', 10)
        if result == "High Risk":
            rec = "Immediate follow-up with a specialist is recommended. Further tests should be conducted to confirm the high-risk profile."
        else:
            rec = "Patient is currently profiled as Low Risk. Recommend routine check-ups and maintenance of a healthy lifestyle."
            
        self.multi_cell(0, 5, rec)
        self.ln(5)

def generate_report(result, inputs, probability):
    """Generates the PDF report and saves it to the output folder."""
    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.chapter_body(inputs, result, probability)
    
    # Save the file with a unique timestamp to prevent file collision
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"patient_report_{timestamp}.pdf"
    full_path = os.path.join("output", filename)
    
    pdf.output(full_path)
    return full_path