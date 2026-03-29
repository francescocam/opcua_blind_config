import asyncio
import logging
from asyncua import Client
from asyncua import ua

_logger = logging.getLogger(__name__)

node_root = 'ns=6;s=::AsGlobalPV:'
node_position_end = '.blindactuator.POS'
node_tr_end = '.blindactuator.TR'
node_reset_end = '.blindactuator.reset_to_new_position_command'
node_new_position_end = '.blindactuator.new_position'
node_no_block_end = '.blindactuator.no_block'


class Blind:

    def __init__(self, server, port, blind):
        self.blind = blind
        self._url = f"opc.tcp://{server}:{port}/"

    async def get_position(self):
        try:
            async with Client(self._url) as client:
                position = await client.get_node(self.full_node(node_position_end)).get_value()
                print(self.blind, "current position is:", position)
        except Exception as e:
            _logger.warning(f'received exception: {e}')

    async def get_runtime(self):
        try:
            async with Client(self._url) as client:
                runtime = await client.get_node(self.full_node(node_tr_end)).get_value()
                print(self.blind, "runtime is:", runtime)
                return runtime
        except Exception as e:
            _logger.warning(f'received exception: {e}')

    async def block_status(self):
        try:
            async with Client(self._url) as client:
                no_block_value = await client.get_node(self.full_node(node_no_block_end)).get_value()
                status = "unblocked" if no_block_value else "blocked"
                print(self.blind, "is:", status)
        except Exception as e:
            _logger.warning(f'received exception: {e}')

    async def set_position(self, value):
        try:
            async with Client(self._url) as client:
                await client.get_node(self.full_node(node_new_position_end)).write_attribute(
                    ua.AttributeIds.Value, ua.DataValue(ua.Variant(value, ua.VariantType.Int16)))
                await client.get_node(self.full_node(node_reset_end)).write_attribute(
                    ua.AttributeIds.Value, ua.DataValue(True))
                await asyncio.sleep(.7)
                await client.get_node(self.full_node(node_reset_end)).write_attribute(
                    ua.AttributeIds.Value, ua.DataValue(False))
        except Exception as e:
            _logger.warning(f'received exception: {e}')
        await asyncio.sleep(.7)
        await self.get_position()

    async def set_open(self):
        run_time = await self.get_runtime()
        await self.set_position(run_time)

    async def unblock(self):
        await self._change_block(True)

    async def block(self):
        await self._change_block(False)

    async def _change_block(self, value):
        try:
            async with Client(self._url) as client:
                await client.get_node(self.full_node(node_no_block_end)).write_attribute(
                    ua.AttributeIds.Value, ua.DataValue(ua.Variant(value, ua.VariantType.Boolean)))
        except Exception as e:
            _logger.warning(f'received exception: {e}')
        await asyncio.sleep(.7)
        await self.get_position()
        await self.block_status()

    def full_node(self, node_end):
        return ''.join([node_root, self.blind, node_end])
