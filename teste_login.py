import pyautogui
import time
import cv2
import numpy as np
import yagmail

# CONFIGURAÇÕES -----------------------------
EMAIL_USER = "vinicius.meneses81@gmail.com"
EMAIL_APP_PASSWORD = "hqik syxf mzmr ahqi"
EMAIL_DESTINO = "vinicius.meneses81@gmail.com"

URL = "https://www.saucedemo.com/v1"
USUARIO = "standard_user"
SENHA = "secret_sauce"

# ------------------------------------------

def abrir_site():
    pyautogui.press('win')
    time.sleep(1)
    pyautogui.write('opera')
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.write(URL)
    pyautogui.press('enter')
    time.sleep(5)

def realizar_login():
    pyautogui.click(415, 302)  # campo usuário
    pyautogui.write(USUARIO)
    pyautogui.click(419, 363)  # campo senha
    pyautogui.write(SENHA)
    pyautogui.click(369, 424)  # botão Login
    time.sleep(3)

def validar_login():
    screenshot_path = "resultado_teste.png"
    pyautogui.screenshot(screenshot_path)
    img_teste = cv2.imread(screenshot_path)
    img_esperada = cv2.imread("sucesso_login.png")  

    gray_teste = cv2.cvtColor(img_teste, cv2.COLOR_BGR2GRAY)
    gray_esperada = cv2.cvtColor(img_esperada, cv2.COLOR_BGR2GRAY)

    diff = cv2.absdiff(gray_teste, gray_esperada)
    erro = np.sum(diff) / (gray_teste.shape[0] * gray_teste.shape[1])

    return erro < 8  # Tolerância de diferença

def enviar_email(resultado):
    yag = yagmail.SMTP(EMAIL_USER, EMAIL_APP_PASSWORD)
    assunto = "Relatório de Teste - Login SauceDemo"
    corpo = f"O teste de login foi {'✅ APROVADO' if resultado else '❌ REPROVADO'}."
    yag.send(to=EMAIL_DESTINO, subject=assunto, contents=corpo, attachments="resultado_teste.png")

def fechar_navegador():
    pyautogui.hotkey('alt', 'f4')

# FLUXO DE TESTE ---------------------------
abrir_site()
realizar_login()
resultado = validar_login()
enviar_email(resultado)
fechar_navegador()
print("Teste finalizado e e-mail enviado com sucesso!")
