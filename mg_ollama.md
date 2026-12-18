# Работа с Ollama

На моем ноутбуке MSI почему-то ollama не может запускать модели на видеокарте GTX 1060.
Появляется ошибка: 
```Error: 500 Internal Server Error: llama-server process has terminated: exit status 0xc0000005: The instruction at 0xp referenced memory at 0xp. The memory could not be s.```

## Решение: запускать модели на CPU *(откючать Vulkan)*

1. Закрой Ollama через Quit Ollama в системном трее.
2. Открой новое окно PowerShell.
3. Выполни команды строго по очереди:
   ```powershell
   $env:OLLAMA_VULKAN="0"
   ```
Проверь:
```powershell
$env:OLLAMA_VULKAN
```
Должно появиться 0.

Теперь запускай сервер:
```powershell
ollama serve
```
4. В появившемся журнале найди строку:
```OLLAMA_VULKAN:false```

Это означает, что Vulkan действительно отключён.

5. Открой второе окно PowerShell и выполни:
```powershell
ollama run gemma3:1b
```

