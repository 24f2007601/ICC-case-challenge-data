"""
Attach real clickable PowerPoint hyperlinks to Appendix A3 (Slide 13)
using exact source URLs from financial_data.md and article_data_source.md.
"""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor

URLS = {
    "01.": "https://entrackr.com/fintrackr/flipkart-group-posts-rs-146-lakh-cr-revenue-in-fy26-losses-stand-at-rs-8468-cr-12679687",
    "02.": "https://www.business-standard.com/companies/news/flipkart-fy26-losses-revenue-margin-roc-consolidated-results-126101500800_1.html",
    "03.": "https://stories.flipkart.com/flipkart-group-consolidated-financials",
    "04.": "https://inc42.com/buzz/flipkart-group-fy26-revenue-nears-%E2%82%B91-5-lakh-cr-loss-narrows-to-%E2%82%B98468-cr/",
    "05.": "https://entrackr.com/fintrackr/flipkart-internet-reports-rs-20493-cr-revenue-in-fy25-losses-down-37-10453435",
    "06.": "https://www.storyboard18.com/brand-marketing/flipkarts-ad-income-jumps-27-to-rs-6317-crore-in-fy25-80906.htm",
    "07.": "https://inc42.com/buzz/amazon-india-fy26-report-card-loss-balloons-48-yoy-revenue-inches-closer-to-%E2%82%B940000-cr/",
    "08.": "https://inc42.com/buzz/meesho-q4-loss-narrows-88-to-%E2%82%B9166-cr/",
    "09.": "https://inc42.com/buzz/cleartrips-fy26-loss-widens-28-yoy-to-%E2%82%B9805-cr-revenue-up-21/",
    "10.": "https://entrackr.com/fintrackr/flipkart-supermoneys-revenue-triples-to-rs-292-cr-in-fy26-losses-up-78-12689749",
    "11.": "https://www.exchange4media.com/advertising-news/myntras-ad-spend-up-105-to-rs2326-crore-as-fy26-revenue-falls-135-159307.html",
    "12.": "https://press.aboutamazon.com/in/2026/3/amazon-announces-zero-referral-fees-on-over-12-5-crore-products-sellers-to-save-up-to-70-in-fees",
    "13.": "https://techcrunch.com/2026/03/09/flipkart-moves-its-headquarters-back-to-india-ahead-of-ipo/",
    "14.": "https://inc42.com/buzz/flipkart-picks-phonepe-chair-rohit-bhagat-to-succeed-kalyan-krishnamurthy/",
    "15.": "https://www.outlookbusiness.com/corporate/flipkarts-former-cxos-seek-fair-and-equitable-treatment-in-esops-amid-ipo-uncertainty",
    "16.": "https://www.livelaw.in/consumer-cases/ccpa-fines-flipkart-5-lakh-for-selling-non-bis-compliant-toys-548689",
    "17.": "https://www.taxscan.in/top-stories/flipkarts-hub-based-collection-and-doorstep-delivery-model-akin-to-courier-service-not-gta-aaar-rules-gst-applicable-1446006",
    "18.": "https://inc42.com/buzz/walmart-probes-flipkart-employees-over-alleged-%E2%82%B9150-cr-kickbacks-report/",
    "19.": "https://www.business-standard.com/amp/companies/news/walmart-s-flipkart-secures-approval-for-direct-lending-in-india-report-125060500781_1.html",
    "20.": "https://upstox.com/news/upstox-originals/investing/flipkart-minutes-is-finding-its-next-customers-in-smaller-cities-can-the-economics-work/article-201368/",
    "21.": "https://www.appsflyer.com/resources/reports/india-ecommerce-marketers/",
    "22.": "https://inc42.com/buzz/shadowfax-ipo-eight-roads-mints-10-4x-return-flipkart-nets-inr-400-cr/",
}

LINK_BLUE = RGBColor(0x1D, 0x4E, 0xD8)

def main(path):
    prs = Presentation(path)
    slide = prs.slides[-1]  # Slide 13 (Appendix A3)
    linked = 0
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        for p in shape.text_frame.paragraphs:
            txt = p.text.strip()
            for prefix, url in URLS.items():
                if txt.startswith(prefix):
                    for run in p.runs:
                        run.hyperlink.address = url
                        run.font.color.rgb = LINK_BLUE
                        run.font.underline = True
                        run.font.size = Pt(9.0)
                    p.space_after = Pt(6.5)
                    linked += 1
                    break
    prs.save(path)
    print(f"Attached {linked} clickable hyperlinks on Slide {len(prs.slides)}.")
    assert linked == len(URLS), f"Expected {len(URLS)} links, attached {linked}"

if __name__ == "__main__":
    main(sys.argv[1])
