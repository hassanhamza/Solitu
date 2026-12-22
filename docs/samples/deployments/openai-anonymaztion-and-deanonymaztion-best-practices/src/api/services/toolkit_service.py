import logging
import uuid
from typing import Optional

from services.state.state_service import StateService
from services.solitu.solitu_service import SolituService

logger = logging.getLogger(__name__)


class ToolkitService:
    def __init__(self, solitu_service: SolituService, state_service: StateService):
        self.solitu_service = solitu_service
        self.state_service = state_service

    def anonymize(self, text: str, session_id: Optional[str] = None, language: Optional[str] = "en") -> dict:
        """Anonymize the given text using Solitu service"""

        entity_mappings = None
        if not session_id:
            logger.info(f"Anonymize called without session_id")
            session_id = str(uuid.uuid4())
            logger.info(f"Generated new session_id: {session_id}")
        else:
            logger.info(f"Anonymize called with session_id: {session_id}")
            entity_mappings = self.state_service.get_state(session_id)

        try:
            anonymized_text, new_entity_mappings = self.solitu_service.anonymize_text(
                session_id, text, language, entity_mappings
            )
            
            # Save the state in the state service
            self.state_service.set_state(session_id, new_entity_mappings)

            return {"session_id": session_id, "text": anonymized_text}
        except Exception as e:
            logger.exception(f"Error during anonymization for session_id {session_id} {e}")
            raise e


    def deanonymize(self, text: str, session_id: str) -> dict:
        """Deanonymize the given text using Solitu service"""

        logger.info(f"Deanonymize endpoint called with session_id: {session_id}")

        entity_mappings = self.state_service.get_state(session_id)
        if entity_mappings is None:
            raise ValueError("Deanonymization is not possible because the session is not found")

        try:
            deanonymized_text = self.solitu_service.deanonymize_text(
                session_id, text, entity_mappings
            )
            return {"text": deanonymized_text}
        except Exception as e:
            logger.exception(f"Error during deanonymization for session_id {session_id}  {e}")
            raise e
