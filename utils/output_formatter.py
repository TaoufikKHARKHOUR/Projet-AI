"""
Output Formatting Utilities for Disease Detection Results
"""
import json
from datetime import datetime
from typing import Dict, List, Optional
from pathlib import Path


class OutputFormatter:
    """Format and structure disease detection results"""
    
    @staticmethod
    def format_detection_result(
        plant_type: str,
        detected_disease: str,
        confidence_score: float,
        visual_symptoms: List[str],
        scientific_knowledge: Optional[Dict] = None,
        image_path: Optional[str] = None
    ) -> Dict:
        """
        Create a structured detection result
        
        Args:
            plant_type: Type of plant (tomato, orange, lemon)
            detected_disease: Name of detected disease
            confidence_score: Detection confidence (0-1)
            visual_symptoms: List of observed symptoms
            scientific_knowledge: Dictionary of scientific information
            image_path: Path to analyzed image
            
        Returns:
            Structured result dictionary
        """
        result = {
            "timestamp": datetime.now().isoformat(),
            "plant_type": plant_type,
            "detected_disease": detected_disease,
            "confidence_score": round(confidence_score, 3),
            "flag_for_review": confidence_score < 0.70,
            "visual_symptoms": visual_symptoms,
            "scientific_knowledge": scientific_knowledge or {
                "available": False,
                "message": "No supporting document knowledge available."
            },
            "recommended_actions": OutputFormatter._generate_recommendations(
                detected_disease, 
                scientific_knowledge,
                confidence_score
            )
        }
        
        if image_path:
            result["image_path"] = str(image_path)
        
        return result
    
    @staticmethod
    def _generate_recommendations(
        disease: str,
        scientific_knowledge: Optional[Dict],
        confidence: float
    ) -> List[str]:
        """Generate actionable recommendations based on detection"""
        recommendations = []
        
        # Low confidence warning
        if confidence < 0.70:
            recommendations.append("⚠️ Low confidence detection - recommend expert verification")
        
        # Use scientific knowledge if available
        if scientific_knowledge and scientific_knowledge.get("available"):
            if "treatment" in scientific_knowledge:
                recommendations.append(f"Treatment: {scientific_knowledge['treatment'][:200]}")
            if "prevention" in scientific_knowledge:
                recommendations.append(f"Prevention: {scientific_knowledge['prevention'][:200]}")
        else:
            # Generic recommendations
            if disease.lower() != "healthy":
                recommendations.extend([
                    "Isolate affected plants from healthy ones",
                    "Remove and dispose of severely infected parts",
                    "Consult agricultural extension services for treatment options",
                    "Monitor neighboring plants for similar symptoms"
                ])
            else:
                recommendations.append("Plant appears healthy - continue regular monitoring")
        
        return recommendations
    
    @staticmethod
    def format_as_json(result: Dict, pretty: bool = True) -> str:
        """Format result as JSON string"""
        if pretty:
            return json.dumps(result, indent=2, ensure_ascii=False)
        return json.dumps(result, ensure_ascii=False)
    
    @staticmethod
    def format_as_text(result: Dict) -> str:
        """Format result as human-readable text"""
        lines = [
            "=" * 60,
            f"PLANT DISEASE ANALYSIS REPORT",
            f"Generated: {result.get('timestamp', 'N/A')}",
            "=" * 60,
            "",
            f"Plant Type: {result['plant_type'].title()}",
            f"Detected Disease: {result['detected_disease']}",
            f"Confidence Score: {result['confidence_score']:.1%}",
            ""
        ]
        
        if result['flag_for_review']:
            lines.append("⚠️ STATUS: FLAGGED FOR HUMAN REVIEW (Low Confidence)")
            lines.append("")
        
        # Visual symptoms
        if result.get('visual_symptoms'):
            lines.append("Visual Symptoms Observed:")
            for symptom in result['visual_symptoms']:
                lines.append(f"  • {symptom}")
            lines.append("")
        
        # Scientific knowledge
        sci_knowledge = result.get('scientific_knowledge', {})
        if sci_knowledge.get('available'):
            lines.append("Scientific Knowledge:")
            lines.append("-" * 60)
            
            for key in ['symptoms', 'causes', 'risk_factors', 'treatment', 'prevention']:
                if key in sci_knowledge:
                    lines.append(f"{key.replace('_', ' ').title()}:")
                    lines.append(f"  {sci_knowledge[key]}")
                    lines.append("")
        else:
            lines.append("Scientific Knowledge: " + sci_knowledge.get('message', 'Not available'))
            lines.append("")
        
        # Recommendations
        if result.get('recommended_actions'):
            lines.append("Recommended Actions:")
            for i, action in enumerate(result['recommended_actions'], 1):
                lines.append(f"  {i}. {action}")
            lines.append("")
        
        lines.append("=" * 60)
        
        return "\n".join(lines)
    
    @staticmethod
    def save_result(result: Dict, output_path: str, format: str = "json"):
        """Save result to file"""
        output_file = Path(output_path)
        
        if format == "json":
            content = OutputFormatter.format_as_json(result)
        else:
            content = OutputFormatter.format_as_text(result)
        
        output_file.write_text(content, encoding='utf-8')
        return output_file
    
    @staticmethod
    def batch_summary(results: List[Dict]) -> Dict:
        """Create summary statistics for batch processing"""
        if not results:
            return {"total": 0, "message": "No results to summarize"}
        
        total = len(results)
        flagged = sum(1 for r in results if r['flag_for_review'])
        diseases = {}
        
        for result in results:
            disease = result['detected_disease']
            diseases[disease] = diseases.get(disease, 0) + 1
        
        avg_confidence = sum(r['confidence_score'] for r in results) / total
        
        return {
            "total_analyzed": total,
            "flagged_for_review": flagged,
            "average_confidence": round(avg_confidence, 3),
            "disease_distribution": diseases,
            "timestamp": datetime.now().isoformat()
        }


if __name__ == "__main__":
    # Test the formatter
    test_result = OutputFormatter.format_detection_result(
        plant_type="tomato",
        detected_disease="Early Blight",
        confidence_score=0.85,
        visual_symptoms=["Dark spots on leaves", "Yellowing", "Concentric rings"],
        scientific_knowledge={
            "available": True,
            "symptoms": "Dark brown spots with concentric rings on older leaves",
            "causes": "Fungus Alternaria solani",
            "treatment": "Remove infected leaves, apply fungicide",
            "prevention": "Crop rotation, proper spacing"
        }
    )
    
    print(OutputFormatter.format_as_text(test_result))
