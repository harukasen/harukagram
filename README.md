<p align="center">    <br>    <b>Telegram MTProto API Framework for Python</b>
    <br>
    <br/>
    <br/>
    <a href="https://github.com/harukasen/harukagram/releases">
        <img src="https://img.shields.io/github/v/release/harukasen/harukagram?logo=github&label=release" alt="Latest GitHub release">
    </a>
    <a href="https://github.com/harukasen/harukagram/blob/dev/COPYING.lesser">
        <img src="https://img.shields.io/badge/license-LGPL--3.0-blue.svg" alt="LGPL-3.0 license">
    </a>
    <a href="https://github.com/harukasen/harukagram">
        <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg" alt="Python 3.8 or newer">
    </a>
</p>

## Harukagram

> Elegant, modern and asynchronous Telegram MTProto API framework in Python for users and bots

Harukagram is an independent **fork of [Kurigram](https://github.com/KurimuzonAkuma/kurigram)**, adapted and rebranded to use HarukaCrypto while preserving the Pyrogram-compatible API. It provides support for the latest Telegram features, including Gifts, Stories, Topics, Business Accounts, and more.

```python
from pyrogram import Client, filters

app = Client("my_account")


@app.on_message(filters.private)
async def hello(client, message):
    await message.reply("Hello from Harukagram!")


app.run()
```

**Harukagram** is a modern, elegant and asynchronous [MTProto API](https://core.telegram.org/mtproto)
framework. It enables you to easily interact with the main Telegram API through a user account (custom client) or a bot
identity (bot API alternative) using Python.

### Key Features

- **Ready**: Install Harukagram with pip and start building your applications right away.
- **Easy**: Makes the Telegram API simple and intuitive, while still allowing advanced usages.
- **Elegant**: Low-level details are abstracted and re-presented in a more convenient way.
- **Fast**: Boosted up by [HarukaCrypto](https://pypi.org/project/HarukaCrypto), a high-performance cryptography library written in Rust.
- **Type-hinted**: Types and methods are all type-hinted, enabling excellent editor support.
- **Async**: Fully asynchronous (also usable synchronously if wanted, for convenience).
- **Powerful**: Full access to Telegram's API to execute any official client action and more.

### Installing

Stable version

``` bash
pip install harukagram
```

Dev version

``` bash
pip install https://github.com/harukasen/harukagram/archive/dev.zip --force-reinstall
```

