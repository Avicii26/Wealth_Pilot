from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.action import PP_ACTION_TYPE
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # --- Design Constants ---
    # Deep Navy Blue Background: #0A192F (R10, G25, B47)
    # Accent Color (Gold/Yellow): #FFD700 (R255, G215, B0)
    # Text White: #FFFFFF
    BG_COLOR = RGBColor(10, 25, 47) 
    ACCENT_COLOR = RGBColor(255, 215, 0)
    TEXT_COLOR = RGBColor(240, 240, 240)
    
    def apply_slide_design(slide):
        """Applies a simple solid background color to the slide."""
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR

    def add_title_slide(prs, title_text, subtitle_text):
        slide_layout = prs.slide_layouts[0] # Title Slide
        slide = prs.slides.add_slide(slide_layout)
        apply_slide_design(slide)
        
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR
        title.text_frame.paragraphs[0].font.bold = True
        title.text_frame.paragraphs[0].font.size = Pt(54)
        
        subtitle.text = subtitle_text
        subtitle.text_frame.paragraphs[0].font.color.rgb = TEXT_COLOR
        subtitle.text_frame.paragraphs[0].font.size = Pt(28)
        return slide

    def add_content_slide(prs, title_text, content_items):
        slide_layout = prs.slide_layouts[1] # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        apply_slide_design(slide)
        
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR
        title.text_frame.paragraphs[0].font.bold = True
        
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        tf.clear() # Clear existing default bullets
        
        for item in content_items:
            p = tf.add_paragraph()
            p.text = item
            p.font.color.rgb = TEXT_COLOR
            p.font.size = Pt(24)
            p.space_after = Pt(14)
            
        return slide

    def add_section_header_slide(prs, title_text):
        slide_layout = prs.slide_layouts[2] # Section Header
        slide = prs.slides.add_slide(slide_layout)
        apply_slide_design(slide)
        
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR
        title.text_frame.paragraphs[0].font.size = Pt(44)
        
        return slide

    def add_navigation_button(slide, target_slide, text="🏠 Home", left=Inches(0.5), top=Inches(6.8)):
        """Adds a button that links to a target slide."""
        width = Inches(1.5)
        height = Inches(0.5)
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.text = text
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(50, 80, 120) # Lighter blue button
        shape.line.color.rgb = ACCENT_COLOR
        
        text_frame = shape.text_frame
        p = text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.color.rgb = RGBColor(255, 255, 255)
        
        # Add Interaction
        click_action = shape.click_action
        click_action.target_slide = target_slide
        click_action.action = PP_ACTION_TYPE.HYPERLINK

    # --- Build Slides ---

    # 1. Title
    title_slide = add_title_slide(prs, "WealthPilot", "The Proactive AI Co-Pilot for Wealth Managers\n\nAvinash & Team")

    # 2. Problem Statement
    problem_slide = add_content_slide(prs, "The Challenge: Data Overload", [
        "❌ Wealth Managers are overwhelmed with data (News, Portfolios, Risk).",
        "❌ Existing tools are 'Passive' - shows charts but no insights.",
        "❌ Manually connecting market news to client impact takes hours.",
        "❌ Outcome: Reactive service and missed opportunities."
    ])

    # 3. Our Solution
    solution_slide = add_content_slide(prs, "The Solution: WealthPilot", [
        "✅ A 'Agentic AI' Workspace.",
        "✅ Proactively monitors market news.",
        "✅ Understands unique client context (Goals, Risk).",
        "✅ Drafts actionable insights automatically.",
        "✅ Powered by Google Gemini 2.5 Flash."
    ])

    # 4. Interactive Menu (Hub)
    hub_slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank
    apply_slide_design(hub_slide)
    
    # Title for Hub
    hub_title = hub_slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    hub_title.text_frame.text = "Core Capabilities (Click to Explore)"
    hub_title.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR
    hub_title.text_frame.paragraphs[0].font.size = Pt(40)
    hub_title.text_frame.paragraphs[0].font.bold = True
    hub_title.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # defined later after creating destination slides
    
    # 5. Feature: Client 360
    feat_1_slide = add_content_slide(prs, "1. Client 360° Dashboard", [
        "• Unified view of Client Demographics & Risk Profile.",
        "• Real-time Portfolio Holdings & Asset Allocation.",
        "• Synthetic high-fidelity data for realistic simulation.",
        "• benefit: Instant context retrieval before any interaction."
    ])

    # 6. Feature: News Impact Agent
    feat_2_slide = add_content_slide(prs, "2. News Impact Agent", [
        "• Autonomous agent scanning live market news (yfinance).",
        "• Filters news specifically for the client's holdings.",
        "• Classifies sentiment: Positive, Negative, or Neutral.",
        "• Benefit: Proactive risk management, not reactive."
    ])

    # 7. Feature: Meeting Prep Agent
    feat_3_slide = add_content_slide(prs, "3. Meeting Prep Agent", [
        "• One-click agenda generation.",
        "• Synthesizes portfolio performance + client goals.",
        "• Generates a 'Call Script' with personalized ice-breakers.",
        "• Benefit: Saves 30-60 mins of prep time per meeting."
    ])

    # 8. Feature: Interactive Chat
    feat_4_slide = add_content_slide(prs, "4. Talk to Your Data", [
        "• Natural Language Interface for complex queries.",
        "• Example: 'How does the tech sector drop affect Client X?'",
        "• Uses RAG (Retrieval Augmented Generation) principles.",
        "• Benefit: Deep insights without complex dashboard filtering."
    ])

    # 9. Architecture
    arch_slide = add_content_slide(prs, "Technical Architecture", [
        "• Frontend: Streamlit (Python)",
        "• AI Core: Google Gemini 2.5 Flash (google-generativeai)",
        "• Data Layer: yfinance (Live Market Data) + Faker (Users)",
        "• Logic: Custom Agentic Workflows",
        "• Deployment: Cloud-ready Dockerized structure."
    ])

    # 10. Business Impact
    impact_slide = add_content_slide(prs, "Business Impact", [
        "🚀 Efficiency: Reduces meeting prep time by 70%.",
        "📈 Retention: Hyper-personalized, proactive client service.",
        "🧠 Intelligence: Junior managers perform like experts.",
        "🔒 Scalable: Handles thousands of client portfolios continuously."
    ])

    # 11. End Slide
    end_slide = add_section_header_slide(prs, "Thank You!\n\nQuestions?")

    # --- Create Buttons on Hub Slide ---
    def create_hub_button(text, target_slide, x, y):
        # Create a large button
        width = Inches(4)
        height = Inches(1.5)
        shape = hub_slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, width, height)
        shape.text = text
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(30, 60, 100)
        shape.line.color.rgb = ACCENT_COLOR
        shape.line.width = Pt(2)
        
        click_action = shape.click_action
        click_action.target_slide = target_slide
        click_action.action = PP_ACTION_TYPE.HYPERLINK
        
        p = shape.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(24)
        p.font.color.rgb = RGBColor(255, 255, 255)

    # Grid layout for 4 buttons
    create_hub_button("Client 360° View", feat_1_slide, Inches(1), Inches(2))
    create_hub_button("News Impact Agent", feat_2_slide, Inches(5.5), Inches(2))
    create_hub_button("Meeting Prep Agent", feat_3_slide, Inches(1), Inches(4))
    create_hub_button("Interactive Chat", feat_4_slide, Inches(5.5), Inches(4))

    # --- Add Navigation Home Buttons to Feature Slides ---
    for s in [feat_1_slide, feat_2_slide, feat_3_slide, feat_4_slide, arch_slide, impact_slide]:
        add_navigation_button(s, hub_slide, text="🔙 Menu")

    # Save
    output_path = 'wealth_pilot/assets/WealthPilot_Enhanced_Jury_Presentation.pptx'
    prs.save(output_path)
    print(f"Presentation saved to {output_path}")

if __name__ == "__main__":
    create_presentation()
