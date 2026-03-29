import argparse
import asyncio
import shutil
import yaml
import questionary
from pathlib import Path
from importlib import resources

from .blind import Blind

USER_CONFIG = Path.home() / '.config' / 'opcua_blind_config' / 'blinds.yaml'

ACTIONS = [
    'block_status',
    'block',
    'unblock',
    'get_position',
    'get_runtime',
    'set_position',
]


def resolve_config(path=None):
    if path:
        return Path(path)
    if USER_CONFIG.exists():
        return USER_CONFIG
    cwd_config = Path('blinds.yaml')
    if cwd_config.exists():
        return cwd_config
    # First run: copy bundled default to user config dir
    USER_CONFIG.parent.mkdir(parents=True, exist_ok=True)
    bundled = resources.files('opcua_blind_config').joinpath('blinds.yaml')
    shutil.copy(str(bundled), USER_CONFIG)
    print(f'Created default config at {USER_CONFIG}')
    return USER_CONFIG


async def main(config_path=None):
    cfg = yaml.safe_load(resolve_config(config_path).read_text())
    server = cfg['server']
    port = cfg['port']

    choices = (
        [questionary.Separator('── First Floor ──')]
        + cfg['first_floor']
        + [questionary.Separator('── Ground Floor ──')]
        + cfg['ground_floor']
    )

    while True:
        selected = await questionary.checkbox(
            'Select blinds (space=toggle, enter=confirm, Ctrl-C=quit):',
            choices=choices,
        ).ask_async()

        if not selected:
            break

        action = await questionary.select('Select action:', choices=ACTIONS).ask_async()
        if action is None:
            break

        position_value = None
        if action == 'set_position':
            raw = await questionary.text('Enter position value (integer):').ask_async()
            if raw is None:
                continue
            try:
                position_value = int(raw)
            except ValueError:
                print('Invalid integer, aborting set_position.')
                continue

        for blind_name in selected:
            blind = Blind(server, port, blind_name)
            if action == 'block_status':
                await blind.block_status()
            elif action == 'block':
                await blind.block()
            elif action == 'unblock':
                await blind.unblock()
            elif action == 'get_position':
                await blind.get_position()
            elif action == 'get_runtime':
                await blind.get_runtime()
            elif action == 'set_position':
                await blind.set_position(position_value)


def run():
    parser = argparse.ArgumentParser(description='Interactive OPC UA blind controller')
    parser.add_argument('--config', help='Path to blinds.yaml config file')
    args = parser.parse_args()
    asyncio.run(main(args.config))
