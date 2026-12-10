import os, textwrap

root = r"C:\xampp\htdocs\christmas"
auth = os.path.join(root, 'auth')
user = os.path.join(root, 'user')
os.makedirs(auth, exist_ok=True)
os.makedirs(user, exist_ok=True)

def page(title, desc, rel, breadcrumb, body, extra_head='', extra_script=''):
    # rel is path prefix like '' or '../'
    nav = f'''
  <div class="topbar"><div class="container"><div>Free delivery on holiday orders over $50</div><div><a href="{rel}auth/login.html">Login</a><a href="{rel}auth/register.html">Sign up</a></div></div></div>
  <header class="header">
    <div class="container">
      <a class="brand" href="{rel}index.html"><img src="{rel}imgs/general/carlos.png" alt="Carlos logo"><span class="brand-name">Carlos</span></a>
      <nav aria-label="Primary"><ul class="nav-links">
        <li><a href="{rel}index.html">Home</a></li>
        <li><a href="{rel}shop.html">Shop</a></li>
        <li><a href="{rel}about.html">Our Story</a></li>
        <li><a href="{rel}contact.html">Contact</a></li>
      </ul></nav>
      <div class="nav-actions">
        <a class="icon-btn" href="{rel}auth/login.html" aria-label="Account"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 21a8 8 0 0 0-16 0"/><circle cx="12" cy="8" r="4"/></svg></a>
        <a class="icon-btn" href="{rel}wishlist.html" aria-label="Wishlist"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s-7.5-4.35-10.2-8.7C.33 9.96 1.1 7.1 3.34 5.34A5.4 5.4 0 0 1 12 6.24a5.4 5.4 0 0 1 8.66-.9c2.24 1.76 3.01 4.62 1.54 6.96C19.5 16.65 12 21 12 21z"/></svg><span class="badge-count" id="wishCount">0</span></a>
        <a class="icon-btn" href="{rel}cart.html" aria-label="Cart"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 5h2l2.1 9.2a1 1 0 0 0 1 .8h7.9a1 1 0 0 0 1-.7L19 8H7"/><circle cx="9" cy="19" r="1.5"/><circle cx="16" cy="19" r="1.5"/></svg><span class="badge-count" id="cartCount">0</span></a>
      </div>
    </div>
  </header>'''
    bc = ' <span>/</span> '.join([f'<a href="{rel}index.html">Home</a>'] + [f'<a href="{href}">{label}</a>' if href else f'<span aria-current="page">{label}</span>' for label, href in breadcrumb])
    footer = f'''
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <img src="{rel}imgs/general/carlos.png" alt="Carlos logo">
          <p>Timeless Christmas pieces for a home full of warmth. Curated with care, delivered with joy.</p>
        </div>
        <div><h4>Shop</h4><ul>
          <li><a href="{rel}shop.html">All Products</a></li>
          <li><a href="{rel}index.html#categories">Collections</a></li>
          <li><a href="{rel}index.html#flash">Flash Sale</a></li>
          <li><a href="{rel}cart.html">Cart</a></li>
        </ul></div>
        <div><h4>Company</h4><ul>
          <li><a href="{rel}about.html">Our Story</a></li>
          <li><a href="{rel}shipping.html">Shipping &amp; Delivery</a></li>
          <li><a href="{rel}faq.html">FAQs</a></li>
          <li><a href="{rel}contact.html">Contact Us</a></li>
        </ul></div>
        <div><h4>Account</h4><ul>
          <li><a href="{rel}auth/login.html">Login</a></li>
          <li><a href="{rel}auth/register.html">Sign Up</a></li>
          <li><a href="{rel}wishlist.html">Wishlist</a></li>
          <li><a href="{rel}user/index.html">My Dashboard</a></li>
        </ul></div>
      </div>
      <div class="footer-bottom"><span>© 2026 Carlos. All rights reserved.</span><span>Secure checkout • Quality gifts • Holiday-ready</span></div>
    </div>
  </footer>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#B11226">
  <link rel="icon" type="image/png" href="{rel}imgs/general/carlos.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
  <style>
    :root{{--red:#B11226;--soft:#E63946;--black:#1C1C1C;--white:#FFF;--cream:#FAF7F2;--gold:#D4AF37;--gray:#6F6F6F;--line:#ece7e2;--max:1200px;--transition:.25s ease}}
    *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}} body{{font-family:'DM Sans',Arial,sans-serif;color:var(--black);background:#fff;line-height:1.6}} img{{display:block;max-width:100%}} a{{color:inherit;text-decoration:none}} button{{font:inherit;color:inherit;background:none;border:none}} ul{{list-style:none}}
    .container{{width:min(1200px,calc(100% - 64px));margin:0 auto}}
    .topbar{{background:var(--black);color:#fff;font-size:12px;letter-spacing:.4px;padding:10px 0}} .topbar .container,.header .container{{display:flex;align-items:center;justify-content:space-between;gap:20px}} .topbar a{{color:#ddd;margin-left:16px}}
    .header{{position:sticky;top:0;z-index:120;background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-bottom:1px solid rgba(0,0,0,.05)}} .header .container{{min-height:78px}}
    .brand{{display:flex;align-items:center;gap:12px}} .brand img{{height:46px;width:auto}} .brand-name{{font-family:'Playfair Display',Georgia,serif;font-size:28px;font-weight:600}}
    .nav-links{{display:flex;gap:24px;list-style:none;font-size:14px;color:#333}} .nav-links a:hover{{color:var(--red)}}
    .nav-actions{{display:flex;gap:10px;align-items:center}}
    .icon-btn{{width:42px;height:42px;border:1px solid #e6e1dc;background:#fff;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;position:relative;color:#222}} .icon-btn:hover{{border-color:#d7cfc7;color:var(--red)}}
    .icon-btn svg{{width:19px;height:19px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
    .badge-count{{position:absolute;top:-5px;right:-5px;min-width:18px;height:18px;padding:0 4px;border-radius:999px;background:var(--red);color:#fff;font-size:10px;line-height:18px;text-align:center;font-weight:600}}
    .breadcrumb{{padding:22px 0 10px;font-size:13px;color:#777}} .breadcrumb a:hover{{color:var(--red)}} .breadcrumb span{{margin:0 8px;color:#bbb}}
    .page-hero{{padding:24px 0 10px}} .eyebrow{{display:inline-flex;align-items:center;gap:10px;color:var(--red);font-size:12px;font-weight:600;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px}} .eyebrow::before{{content:'';width:28px;height:1px;background:var(--red)}}
    h1{{font-family:'Playfair Display',Georgia,serif;font-size:clamp(30px,4vw,48px);line-height:1.15;font-weight:600;margin-bottom:12px}} .lead{{color:#666;font-size:15px;max-width:760px;line-height:1.9}}
    .section{{padding:26px 0 50px}}
    .card{{border:1px solid var(--line);background:#fff}}
    .btn{{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:14px 24px;font-size:13px;font-weight:600;letter-spacing:.4px;border:1px solid transparent;cursor:pointer;transition:all var(--transition)}} .btn-primary{{background:var(--red);color:#fff}} .btn-primary:hover{{background:#951022}} .btn-outline{{background:#fff;color:#1c1c1c;border-color:#d8d2cc}} .btn-outline:hover{{border-color:#1c1c1c}}
    .footer{{background:#181818;color:#d8d8d8;padding:56px 0 0;margin-top:40px}} .footer-grid{{display:grid;grid-template-columns:1.2fr 1fr 1fr 1.2fr;gap:34px;padding-bottom:34px;border-bottom:1px solid rgba(255,255,255,.1)}} .footer-brand img{{height:54px;margin-bottom:16px}} .footer h4{{color:#fff;font-size:13px;letter-spacing:1.4px;text-transform:uppercase;margin-bottom:16px;font-weight:600}} .footer ul{{list-style:none}} .footer li{{margin-bottom:10px}} .footer a:hover{{color:#fff}} .footer p{{font-size:14px;line-height:1.8;color:#bfbfbf}} .footer-bottom{{padding:18px 0 28px;font-size:13px;color:#999;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}}
    .toast{{position:fixed;bottom:22px;left:50%;transform:translateX(-50%) translateY(16px);background:#1f1f1f;color:#fff;padding:12px 18px;font-size:14px;box-shadow:0 10px 24px rgba(0,0,0,.2);z-index:500;opacity:0;pointer-events:none;transition:all .25s ease;max-width:min(560px,calc(100vw - 40px));text-align:center}} .toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    {extra_head}
    @media (max-width:980px){{.footer-grid{{grid-template-columns:repeat(2,1fr)}}}}
    @media (max-width:680px){{.container{{width:calc(100% - 40px)}}.nav-links{{display:none}}.brand img{{height:40px}}.brand-name{{font-size:24px}}.footer-grid{{grid-template-columns:1fr}}}}
  </style>
</head>
<body>
{nav}
  <main class="container">
    <div class="breadcrumb">{bc}</div>
    {body}
  </main>
{footer}
  <script>
    (function(){{ 
      function load(k){{ try{{return JSON.parse(localStorage.getItem(k))||[]}}catch(e){{return []}} }}
      function updateBadges(){{ const c=load('carlos_cart'); const w=load('carlos_wishlist'); const cc=document.getElementById('cartCount'); const wc=document.getElementById('wishCount'); if(cc) cc.textContent=c.reduce((s,i)=>s+(Number(i.qty)||0),0); if(wc) wc.textContent=w.length; }}
      window.showToast=function(msg){{ const t=document.getElementById('toast'); if(!t) return; t.textContent=msg; t.classList.add('show'); clearTimeout(window.__t); window.__t=setTimeout(()=>t.classList.remove('show'),2200); }};
      updateBadges();
      {extra_script}
    }})();
  </script>
</body>
</html>'''
