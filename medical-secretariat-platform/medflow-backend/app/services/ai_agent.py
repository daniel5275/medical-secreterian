import re
from typing import Dict, Any, List


class MedFlowAIAgent:
    """AI Agent responsible for intent detection, slot optimization, billing reminders, and automated workflow triggers."""

    @staticmethod
    def detect_intent(message_text: str) -> Dict[str, Any]:
        text = message_text.lower()

        if any(w in text for w in ["rendez-vous", "rdv", "reserver", "prendre rdv", "créneau", "creneau"]):
            return {
                "intent": "appointment_booking",
                "confidence": 0.95,
                "suggested_actions": ["Afficher créneaux disponibles", "Dr. Mohamed (Cardiologie)", "Confirmer RDV Mardi 15:00"],
            }
        elif any(w in text for w in ["certificat", "ordonnance", "analyse", "document", "dossier"]):
            return {
                "intent": "document_request",
                "confidence": 0.92,
                "suggested_actions": ["Demander Certificat médical", "Demander Ordonnance", "Vérifier statut document"],
            }
        elif any(w in text for w in ["facture", "paiement", "dette", "solde", "reste", "payer", "dt", "tnd"]):
            return {
                "intent": "billing_inquiry",
                "confidence": 0.90,
                "suggested_actions": ["Consulter solde restant (40 DT)", "Envoyer reçu de paiement", "Demander échelonnement"],
            }
        elif any(w in text for w in ["horaire", "disponible", "disponibilité", "quand"]):
            return {
                "intent": "availability_check",
                "confidence": 0.88,
                "suggested_actions": ["Voir planning Dr. Mohamed", "Voir créneaux disponibles"],
            }
        else:
            return {
                "intent": "general_help",
                "confidence": 0.70,
                "suggested_actions": ["Prendre RDV", "Ordonnance", "Certificat", "Facture"],
            }

    @staticmethod
    def generate_ai_reply(intent: str, user_name: str = "Patient", context: Dict[str, Any] = None) -> Dict[str, Any]:
        if intent == "appointment_booking":
            reply = (
                f"Bonjour {user_name} ! 🤖 Assistant MedFlow à votre service.\n"
                f"Le Dr. Mohamed est disponible : \n"
                f"• Mardi à 15:00\n"
                f"• Jeudi à 10:30\n"
                f"Souhaitez-vous réserver l'un de ces créneaux ?"
            )
            return {
                "reply": reply,
                "intent": intent,
                "data": {
                    "doctor_name": "Dr. Mohamed Ben Ammar",
                    "available_slots": ["Mardi 15:00", "Jeudi 10:30"],
                },
                "suggested_actions": ["Confirmer Mardi 15:00", "Confirmer Jeudi 10:30", "Autre créneau"],
            }
        elif intent == "document_request":
            reply = (
                f"Votre demande de document a bien été prise en compte par le secrétariat MedFlow. 📄\n"
                f"Mme Sarah (Secrétaire) a reçu la notification et prépare votre certificat/ordonnance. "
                f"Vous recevrez une alerte dès la mise à disposition !"
            )
            return {
                "reply": reply,
                "intent": intent,
                "data": {"status": "transmitted_to_secretary", "secretary": "Sarah Trabelsi"},
                "suggested_actions": ["Voir mes documents", "Contacter le secrétariat"],
            }
        elif intent == "billing_inquiry":
            reply = (
                f"Voici votre situation de facturation actuelle 💳 :\n"
                f"• Consultation totale : 70 DT\n"
                f"• Montant réglé : 30 DT\n"
                f"• Solde restant à régler : 40 DT\n\n"
                f"Vous pouvez régler le solde directement au secrétariat ou demander un rappel."
            )
            return {
                "reply": reply,
                "intent": intent,
                "data": {"total": 70, "paid": 30, "remaining": 40, "currency": "DT"},
                "suggested_actions": ["Enregistrer un paiement", "Rappel par notification"],
            }
        elif intent == "availability_check":
            reply = (
                f"📅 Les prochains créneaux disponibles au cabinet MedFlow :\n"
                f"• Aujourd'hui : 15:00, 16:30\n"
                f"• Demain : 09:00, 11:30"
            )
            return {
                "reply": reply,
                "intent": intent,
                "data": {"slots": ["15:00", "16:30", "09:00", "11:30"]},
                "suggested_actions": ["Réserver 15:00", "Réserver 09:00"],
            }
        else:
            reply = (
                f"Bonjour ! Comment puis-je vous aider aujourd'hui sur MedFlow ? 🩺\n"
                f"Je peux vous assister pour prendre un rendez-vous, suivre vos factures (DT), "
                f"ou demander un document médical."
            )
            return {
                "reply": reply,
                "intent": intent,
                "suggested_actions": ["Prendre RDV", "Ordonnance", "Certificat", "Facture"],
            }
