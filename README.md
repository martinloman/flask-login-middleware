# Flask Middleware Demo

En enkel Flask-applikation som demonstrerar autentiserings-middleware för att skydda routes.

## Vad är Middleware?

**Middleware** är ett designmönster som låter dig köra kod innan eller efter att en request når din route-hanterare. I denna Flask-applikation implementeras middleware med hjälp av **decorators**.

### Hur Middleware Fungerar

`@login_required` middleware i denna applikation:

1. **Fångar upp request** innan den når den skyddade routen
2. **Kontrollerar sessionen** för att se om en användare är inloggad (`'user'` finns i sessionen)
3. **Fattar ett beslut**:
   - Om autentiserad → Tillåt request att fortsätta till route-hanteraren
   - Om INTE autentiserad → Omdirigera till inloggningssidan

### Middleware Flödesdiagram

```
Förfrågan → @login_required Middleware → Skyddad Route-hanterare
            |                              |
            |                              |
            ├─ Kontrollera Session         |
            |                              |
            ├─ Användare inloggad? ──JA──→ Kör route-funktion
            |                              Returnera svar
            └─ Användare inloggad? ──NEJ─→ Omdirigera till login
                                           (route körs aldrig)
```

### Varför Använda Middleware?

**Återanvändbar kod**: Skriv autentiseringslogik en gång, applicera på många routes  
**Separation av ansvar**: Håll autentisering separerad från affärslogik  
**Underhållbarhet**: Uppdatera autentisering på ett ställe  
**Renare kod**: Routes fokuserar på sin kärnfunktionalitet  

### Exempel på Användning

```python
@app.route('/protected')
@login_required  # ← Detta är middleware
def protected_route():
    # Denna kod körs bara om användaren är autentiserad
    return render_template('protected.html')
```

## Installation & Konfiguration


## Routes

### Publika routes (Ingen Autentisering Krävs)

#### 1. Hem
- **URL**: `/`
- **Metod**: `GET`
- **Beskrivning**: Välkomstsida med information

#### 2. Publik Route
- **URL**: `/public`
- **Metod**: `GET`
- **Beskrivning**: En publik route som alla kan komma åt

### Autentiserings-Routes

#### 3. Login
- **URL**: `/login`
- **Metod**: `GET`, `POST`
- **Beskrivning**: Autentisera användare och skapa session
- **GET**: Visar inloggningsformulär
- **POST**: Tar emot användarnamn och lösenord från formuläret

#### 4. Logout
- **URL**: `/logout`
- **Metod**: `GET`
- **Beskrivning**: Rensa användarsession

### Skyddade Routes (Autentisering Krävs)

#### 5. Skyddad Route
- **URL**: `/protected`
- **Metod**: `GET`
- **Beskrivning**: En route skyddad av middleware - kräver inloggning
- **Middleware**: `@login_required`

#### 6. Profil-Route
- **URL**: `/profile`
- **Metod**: `GET`
- **Beskrivning**: Användarprofil - också skyddad av middleware
- **Middleware**: `@login_required`

## Hårdkodade Inloggningsuppgifter

För testning, använd dessa inloggningsuppgifter:

| Användarnamn | Lösenord     |
|--------------|--------------|
| admin        | password123  |
| user         | mypass456    |


## Licens

Detta är en demo-applikation för utbildningsändamål.
