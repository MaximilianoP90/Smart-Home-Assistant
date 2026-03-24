import pytest
from unittest.mock import AsyncMock, MagicMock
from services.state_machine import state_machine
import uuid

@pytest.mark.asyncio
async def test_request_state_change():
    # Mock DB Session
    mock_db = AsyncMock()
    mock_device = MagicMock()
    mock_device.name = "Test Light"
    mock_device.mqtt_topic = "test_light"
    
    mock_device_state = MagicMock()
    mock_device_state.attributes = {}
    
    # Setup mock returns
    mock_execute_result = AsyncMock()
    mock_execute_result.scalars.return_value.first.side_effect = [mock_device_state, mock_device]
    mock_db.execute.return_value = mock_execute_result
    
    # Execute request
    device_id = uuid.uuid4()
    success = await state_machine.request_state_change(mock_db, device_id, "ON_SOLID", {"brightness": 100})
    
    # Verify processing logic
    assert success is True
    assert mock_device_state.current_value == "TRANSITIONING"
    assert mock_device_state.attributes["pending_target"] == "ON_SOLID"
    assert mock_device_state.attributes["brightness"] == 100
    mock_db.add.assert_called_once() # Should add EventLog
    mock_db.commit.assert_called_once()
