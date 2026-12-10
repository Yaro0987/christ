from _make_pages import page, root, auth, user
import os

# SHOP
shop_body = r'''
    <div class="page-hero">
      <span class="eyebrow">The Christmas shop</span>
      <h1>Shop All Products</h1>
      <p class="lead">Browse our full Christmas collection — ornaments, candles, décor, and thoughtful gifts. Every item is selected to make the season feel warm, elegant, and memorable.</p>
    </div>
    <section class="section">
      <div class="shop-toolbar">
        <div class="shop-search"><input type="text" id="shopSearch" placeholder="Search products by name or category..." aria-label="Search products"></div>
        <div class="shop-filter">
          <button class="pill active" data-filter="all">All</button>
          <button class="pill" data-filter="ornaments">Ornaments</button>
          <button class="pill" data-filter="candles">Candles</button>
          <button class="pill" data-filter="decor">Décor</button>
          <button class="pill" data-filter="gifts">Gifts</button>
        </div>
      </div>
      <div class="shop-count" id="shopCount"></div>
      <div class="product-grid" id="shopGrid"></div>
    </section>
'''
shop_extra_head = r'''
    .shop-toolbar{display:flex;justify-content:space-between;gap:16px;align-items:flex-end;flex-wrap:wrap;margin-bottom:18px}
    .shop-search{flex:1;min-width:240px;max-width:420px}
    .shop-search input{width:100%;padding:14px 16px;border:1px solid #ddd;font:inherit;font-size:14px;outline:none}.shop-search input:focus{border-color:var(--red)}
    .shop-filter{display:flex;gap:8px;flex-wrap:wrap}
    .pill{padding:10px 16px;border:1px solid #e5e0db;background:#fff;font-size:12px;font-weight:600;cursor:pointer;color:#555}.pill.active,.pill:hover{border-color:var(--red);color:var(--red);background:#fff8f8}
    .shop-count{font-size:13px;color:#777;margin-bottom:18px}
    .product-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}
    .product-card{background:#fff}
    .product-media{position:relative;aspect-ratio:4/5;background:#f5f2ef;overflow:hidden;border:1px solid #f0ece8}
    .product-media img{width:100%;height:100%;object-fit:cover;transition:transform .5s ease}
    .product-card:hover .product-media img{transform:scale(1.03)}
    .product-badge{position:absolute;top:12px;left:12px;z-index:2;padding:6px 10px;background:var(--red);color:#fff;font-size:10px;font-weight:700;letter-spacing:.5px;text-transform:uppercase}
    .product-actions{position:absolute;left:12px;right:12px;bottom:12px;display:flex;gap:8px;transform:translateY(10px);opacity:0;transition:all .25s ease}
    .product-card:hover .product-actions{transform:translateY(0);opacity:1}
    .quick-add{flex:1;padding:12px 10px;background:#fff;border:1px solid #eee;font-size:12px;font-weight:600;cursor:pointer}.quick-add:hover{background:var(--red);color:#fff;border-color:var(--red)}
    .product-info{padding:14px 2px 0}.product-category{font-size:11px;color:#888;text-transform:uppercase;letter-spacing:1px;margin-bottom:6px}
    .product-info h3{font-size:15px;font-weight:500;margin-bottom:8px;line-height:1.45}.product-info h3 a:hover{color:var(--red)}
    .price-row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}.price{font-size:15px;font-weight:600;color:var(--red)} .price.old{font-size:13px;color:#999;text-decoration:line-through;font-weight:400}
    @media (max-width:980px){.product-grid{grid-template-columns:repeat(2,1fr)}}
    @media (max-width:560px){.product-grid{grid-template-columns:1fr 1fr;gap:14px}.product-actions{opacity:1;transform:none;position:static;padding:10px 0 0;background:transparent}.product-media{aspect-ratio:4/4.8}}
'''
shop_script = r'''
      const grid = document.getElementById('shopGrid');
      const search = document.getElementById('shopSearch');
      const countEl = document.getElementById('shopCount');
      let all = [];
      let activeFilter = 'all';
      function money(n,c){ return c==='NGN' ? '₦'+Number(n||0).toLocaleString() : '$'+Number(n||0).toFixed(2); }
      function esc(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
      function catKey(p){ const c=(p.category||'').toLowerCase(); if(c.includes('ornament')) return 'ornaments'; if(c.includes('candle')) return 'candles'; if(c.includes('decor')||c.includes('home')||c.includes('tree')||c.includes('wreath')) return 'decor'; return 'gifts'; }
      function render(){
        const q = (search.value||'').toLowerCase().trim();
        let list = all.filter(p=>p.image);
        if(activeFilter!=='all') list = list.filter(p=>catKey(p)===activeFilter);
        if(q) list = list.filter(p=> ((p.name||'')+' '+(p.category||'')+' '+(p.id||'')).toLowerCase().includes(q));
        countEl.textContent = list.length + ' product' + (list.length===1?'':'s');
        grid.innerHTML = list.map(p=>{
          const img = esc(p.image||''); const name=esc(p.name||'Product'); const id=encodeURIComponent(p.id||'');
          const badge = p.badge ? `<span class="product-badge">${esc(p.badge)}</span>` : '';
          const old = p.originalPrice ? `<span class="price old">${esc(money(p.originalPrice,p.currency))}</span>` : '';
          return `<article class="product-card">
            <div class="product-media">${badge}<a href="product.html?id=${id}"><img src="${img}" alt="${name}" loading="lazy"></a>
              <div class="product-actions"><button class="quick-add" data-id="${esc(p.id||'')}" data-name="${name}" data-price="${Number(p.price||0)}" data-currency="${esc(p.currency||'USD')}" data-image="${img}">Add to Cart</button></div>
            </div>
            <div class="product-info"><div class="product-category">${esc(p.category||'')}</div><h3><a href="product.html?id=${id}">${name}</a></h3><div class="price-row"><span class="price">${esc(p.priceDisplay||money(p.price,p.currency))}</span>${old}</div></div>
          </article>`;
        }).join('') || '<div style="padding:30px 0;color:#777;">No products found.</div>';
        grid.querySelectorAll('.quick-add').forEach(btn=>btn.addEventListener('click', ()=>{
          const cart = load('carlos_cart');
          const id = btn.dataset.id; const name = btn.dataset.name;
          const found = cart.find(i=>i.id===id||i.name===name);
          if(found) found.qty += 1; else cart.push({id:id,name:name,price:Number(btn.dataset.price||0),currency:btn.dataset.currency||'USD',image:btn.dataset.image||'',qty:1});
          localStorage.setItem('carlos_cart', JSON.stringify(cart)); updateBadges(); showToast('Added to cart: ' + name);
        }));
      }
      document.querySelectorAll('[data-filter]').forEach(btn=>btn.addEventListener('click', ()=>{ activeFilter = btn.dataset.filter; document.querySelectorAll('[data-filter]').forEach(b=>b.classList.toggle('active', b===btn)); render(); }));
      search.addEventListener('input', render);
      fetch('products.json').then(r=>r.json()).then(db=>{ all = Array.isArray(db.products)?db.products:[]; render(); }).catch(()=>{ countEl.textContent='Could not load products. Open via localhost/XAMPP.'; });
'''

open(os.path.join(root,'shop.html'),'w',encoding='utf-8').write(page(
    'Shop All Products | Carlos — Christmas Shop',
    'Browse all Carlos Christmas products including ornaments, candles, décor, and gifts.',
    '', [('Shop', None)], shop_body, shop_extra_head, shop_script
))

# ABOUT
open(os.path.join(root,'about.html'),'w',encoding='utf-8').write(page(
    'Our Story | Carlos — Christmas Shop',
    'Learn about Carlos and our passion for beautiful Christmas gifts and décor.',
    '', [('Our Story', None)],
    r'''
    <div class="page-hero">
      <span class="eyebrow">Our story</span>
      <h1>Made for the moments that matter.</h1>
      <p class="lead">Carlos was created to bring warmth, beauty, and a little magic to every holiday celebration. We curate Christmas gifts, ornaments, candles, and décor that feel thoughtful, timeless, and joyful.</p>
    </div>
    <section class="section">
      <div class="two-col">
        <div class="card pad">
          <h2>Why Carlos</h2>
          <p>We believe the best holiday pieces are the ones that become part of your memories — the ornament you unwrap every year, the candle that makes home feel cozy, the gift that makes someone smile.</p>
          <p>Our collection is carefully selected for quality, charm, and festive style, so you can shop with confidence and celebrate beautifully.</p>
          <div style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap;">
            <a class="btn btn-primary" href="shop.html">Shop the Collection</a>
            <a class="btn btn-outline" href="contact.html">Contact Us</a>
          </div>
        </div>
        <div class="card media-card"><img src="imgs/slides/photo-1512389142860-9c449e58a543-w1200.jpg" alt="Elegant Christmas décor and gifts"></div>
      </div>
      <div class="values">
        <div class="value card pad"><h3>Curated Quality</h3><p>Every product is chosen for its look, feel, and festive charm.</p></div>
        <div class="value card pad"><h3>Gift-Ready</h3><p>Thoughtful picks that make giving easy and meaningful.</p></div>
        <div class="value card pad"><h3>Seasonal Magic</h3><p>Pieces designed to bring warmth and wonder to your home.</p></div>
      </div>
    </section>
    ''',
    r'''
    .two-col{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:stretch}
    .pad{padding:32px}
    .pad h2{font-family:'Playfair Display',Georgia,serif;font-size:32px;margin-bottom:14px;font-weight:600}
    .pad p{color:#666;line-height:1.9;margin-bottom:14px}
    .media-card{overflow:hidden;min-height:360px}.media-card img{width:100%;height:100%;object-fit:cover}
    .values{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:24px}
    .value h3{font-size:18px;margin-bottom:8px;font-weight:600}.value p{color:#666;line-height:1.8;font-size:14px}
    @media (max-width:900px){.two-col,.values{grid-template-columns:1fr}.media-card{min-height:280px}}
    ''',
    ''
))

# CONTACT
open(os.path.join(root,'contact.html'),'w',encoding='utf-8').write(page(
    'Contact Us | Carlos — Christmas Shop',
    'Get in touch with Carlos for help with orders, products, and holiday shopping.',
    '', [('Contact Us', None)],
    r'''
    <div class="page-hero">
      <span class="eyebrow">Contact</span>
      <h1>We’re here to help.</h1>
      <p class="lead">Have a question about an order, a product, or holiday gifting? Send us a message and we’ll get back to you as soon as possible.</p>
    </div>
    <section class="section">
      <div class="two-col">
        <div class="card pad">
          <h2>Send a message</h2>
          <form id="contactForm" class="form">
            <label>Full name<input type="text" required placeholder="Your name"></label>
            <label>Email address<input type="email" required placeholder="you@example.com"></label>
            <label>Subject<input type="text" required placeholder="How can we help?"></label>
            <label>Message<textarea rows="6" required placeholder="Write your message..."></textarea></label>
            <button type="submit" class="btn btn-primary">Send Message</button>
          </form>
        </div>
        <div class="card pad info">
          <h2>Contact details</h2>
          <div class="info-block"><span>Email</span><strong>hello@carlos.com</strong></div>
          <div class="info-block"><span>Phone</span><strong>+1 (555) 012-3456</strong></div>
          <div class="info-block"><span>Hours</span><strong>Mon – Sat, 9:00 AM – 6:00 PM</strong></div>
          <div class="info-block"><span>Help topics</span><strong><a href="shipping.html" style="color:var(--red);text-decoration:underline;">Shipping & Delivery</a> · <a href="faq.html" style="color:var(--red);text-decoration:underline;">FAQs</a></strong></div>
          <div class="note">For order questions, please include your order reference so we can assist you faster.</div>
        </div>
      </div>
    </section>
    ''',
    r'''
    .two-col{display:grid;grid-template-columns:1.1fr .9fr;gap:24px}
    .pad{padding:32px} .pad h2{font-family:'Playfair Display',Georgia,serif;font-size:30px;margin-bottom:16px;font-weight:600}
    .form{display:grid;gap:14px}
    .form label{display:grid;gap:8px;font-size:13px;font-weight:600;color:#333}
    .form input,.form textarea{padding:14px 16px;border:1px solid #ddd;font:inherit;font-size:14px;outline:none;width:100%;background:#fff}
    .form input:focus,.form textarea:focus{border-color:var(--red)}
    .info-block{padding:14px 0;border-bottom:1px solid var(--line)} .info-block span{display:block;font-size:11px;text-transform:uppercase;letter-spacing:1px;color:#888;margin-bottom:5px} .info-block strong{font-size:15px;color:#222;font-weight:500}
    .note{margin-top:20px;padding:16px;background:var(--cream);color:#666;line-height:1.8;font-size:14px}
    @media (max-width:900px){.two-col{grid-template-columns:1fr}}
    ''',
    r'''
      document.getElementById('contactForm').addEventListener('submit', function(e){ e.preventDefault(); showToast('Message sent (demo). We\'ll get back to you soon.'); this.reset(); });
    '''
))

# SHIPPING
open(os.path.join(root,'shipping.html'),'w',encoding='utf-8').write(page(
    'Shipping & Delivery | Carlos — Christmas Shop',
    'Shipping and delivery information for Carlos Christmas Shop.',
    '', [('Shipping & Delivery', None)],
    r'''
    <div class="page-hero">
      <span class="eyebrow">Shipping & delivery</span>
      <h1>Delivery made simple for the season.</h1>
      <p class="lead">Everything you need to know about shipping, delivery times, and order support at Carlos.</p>
    </div>
    <section class="section">
      <div class="info-grid">
        <div class="card pad"><h3>Processing time</h3><p>Orders are typically processed within 1–2 business days. During peak holiday periods, processing may take a little longer.</p></div>
        <div class="card pad"><h3>Delivery options</h3><p>We offer standard and express delivery options at checkout. Delivery fees and estimates are shown before you complete your order.</p></div>
        <div class="card pad"><h3>Free delivery</h3><p>Enjoy free delivery on eligible holiday orders over $50 (or local equivalent where applicable).</p></div>
        <div class="card pad"><h3>Order tracking</h3><p>Once your order ships, you’ll receive a confirmation with tracking details when available.</p></div>
        <div class="card pad"><h3>Returns & exchanges</h3><p>If something isn’t right, contact us within 7 days of delivery and we’ll help you with a return or exchange where eligible.</p></div>
        <div class="card pad"><h3>Need help?</h3><p>Our team is happy to assist. <a href="contact.html" style="color:var(--red);text-decoration:underline;">Contact us</a> for support with your order.</p></div>
      </div>
    </section>
    ''',
    r'''
    .info-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
    .pad{padding:28px}.pad h3{font-size:20px;font-family:'Playfair Display',Georgia,serif;margin-bottom:10px;font-weight:600}.pad p{color:#666;line-height:1.85;font-size:14px}
    @media (max-width:900px){.info-grid{grid-template-columns:1fr}}
    ''',
    ''
))

# FAQ
open(os.path.join(root,'faq.html'),'w',encoding='utf-8').write(page(
    'FAQs | Carlos — Christmas Shop',
    'Frequently asked questions about Carlos Christmas Shop.',
    '', [('FAQs', None)],
    r'''
    <div class="page-hero">
      <span class="eyebrow">FAQs</span>
      <h1>Frequently asked questions.</h1>
      <p class="lead">Quick answers to common questions about shopping with Carlos.</p>
    </div>
    <section class="section">
      <div class="faq-list">
        <details class="faq card" open><summary>How do I place an order?</summary><div class="faq-a">Browse our shop, add items to your cart, and proceed to checkout. You can review your order details before completing payment.</div></details>
        <details class="faq card"><summary>What payment methods do you accept?</summary><div class="faq-a">We support secure payment options including Paystack at checkout (and other options shown on the payment page).</div></details>
        <details class="faq card"><summary>How long does delivery take?</summary><div class="faq-a">Delivery times depend on your location and selected shipping method. Estimates are shown at checkout. See our <a href="shipping.html" style="color:var(--red);text-decoration:underline;">Shipping & Delivery</a> page for details.</div></details>
        <details class="faq card"><summary>Can I save items for later?</summary><div class="faq-a">Yes. Use the wishlist heart on products or the wishlist page to save your favorites.</div></details>
        <details class="faq card"><summary>How do I contact support?</summary><div class="faq-a">You can reach us via the <a href="contact.html" style="color:var(--red);text-decoration:underline;">Contact page</a> and we’ll be happy to help.</div></details>
      </div>
    </section>
    ''',
    r'''
    .faq-list{display:grid;gap:14px;max-width:900px}
    .faq{padding:0;overflow:hidden}
    .faq summary{padding:20px 22px;cursor:pointer;font-weight:600;font-size:15px;list-style:none;position:relative;padding-right:44px}
    .faq summary::-webkit-details-marker{display:none}
    .faq summary::after{content:'+';position:absolute;right:20px;top:18px;font-size:20px;color:var(--red)}
    .faq[open] summary::after{content:'–'}
    .faq-a{padding:0 22px 22px;color:#666;line-height:1.9;font-size:14px}
    ''',
    ''
))

print('ok')
