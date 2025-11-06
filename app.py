from flask import Flask, request, session, redirect, url_for, render_template
from functools import wraps

app = Flask(__name__)
# Hemlig nyckel för sessionshantering (i produktion, använd miljövariabler)
app.secret_key = 'your-secret-key-here-change-in-production'

# Hårdkodade inloggningsuppgifter för enkel autentisering
USERS = {
    'admin': 'password123',
    'user': 'mypass456'
}


# ========== MIDDLEWARE-FUNKTION ==========
def login_required(f):
    """
    Middleware-decorator som skyddar routes genom att kontrollera användarautentisering.
    
    Denna middleware:
    1. Kontrollerar om 'user' finns i sessionen (betyder att användaren är inloggad)
    2. Om användaren är autentiserad, tillåter requesten att fortsätta till den skyddade routen
    3. Om användaren INTE är autentiserad, omdirigerar till inloggningssidan
    
    Användning: Applicera @login_required decorator på alla routes som behöver skydd
    """
    @wraps(f) # Bevarar ursprunglig funktions metadata
    def decorated_function(*args, **kwargs):
        # Kontrollera om 'user'-nyckeln finns i sessionen
        if 'user' not in session:
            # Användaren är inte inloggad - omdirigera till inloggningssidan
            return redirect(url_for('login_page'))
        
        # Användaren är autentiserad - fortsätt till den skyddade routen
        return f(*args, **kwargs)
    
    return decorated_function


# ========== PUBLIKA ROUTES ==========
@app.route('/')
def home():
    """Publik route - tillgänglig för alla utan autentisering"""
    logged_in = 'user' in session
    username = session.get('user', '')
    return render_template('home.html', logged_in=logged_in, username=username)


@app.route('/public')
def public_route():
    """Publik route - tillgänglig för alla utan autentisering"""
    return render_template('public.html')


@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """
    Login-route som validerar inloggningsuppgifter och skapar en session.
    
    GET: Visar inloggningsformuläret
    POST: Bearbetar inloggningsuppgifter
    """
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validera inloggningsuppgifter mot hårdkodade användare
        if username in USERS and USERS[username] == password:
            # Inloggningsuppgifterna är giltiga - skapa session
            session['user'] = username
            return redirect(url_for('home'))
        
        # Ogiltiga inloggningsuppgifter - visa fel
        return render_template('login.html', error='Invalid credentials. Please try again.')
    
    # GET-förfrågan - visa inloggningsformulär
    return render_template('login.html')


@app.route('/logout')
def logout():
    """Logout-route som rensar sessionen"""
    session.clear()
    return redirect(url_for('home'))


# ========== SKYDDAD ROUTE ==========
@app.route('/protected')
@login_required  # Denna middleware kontrollerar om användaren är autentiserad
def protected_route():
    """
    Skyddad route - endast tillgänglig för autentiserade användare.
    
    @login_required middleware körs INNAN denna funktion:
    - Den kontrollerar om 'user' finns i sessionen
    - Om inte autentiserad, omdirigerar middleware till login och denna funktion körs aldrig
    - Om autentiserad, tillåter middleware att exekveringen fortsätter här
    
    Denna funktion körs endast om användaren är inloggad.
    """
    # Vid denna punkt vet vi att användaren är autentiserad (middleware passerad)
    current_user = session.get('user')
    return render_template('protected.html', current_user=current_user)


@app.route('/profile')
@login_required  # Ett annat exempel på skyddad route som använder samma middleware
def profile():
    """
    En annan skyddad route som demonstrerar återanvändbarhet av middleware.
    
    Samma @login_required middleware skyddar denna route.
    Detta visar hur middleware enkelt kan appliceras på flera routes.
    """
    current_user = session.get('user')
    return render_template('profile.html', current_user=current_user)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
