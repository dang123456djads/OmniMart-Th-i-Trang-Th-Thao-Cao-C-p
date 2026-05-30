import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Crown, Lock, Sparkles, Gift, Compass, ShieldCheck, ArrowRight } from 'lucide-react';
import client from '../api/client';

const SpecialOffers = () => {
  const { user } = useAuth();
  const [vipDeals, setVipDeals] = useState([]);
  const [loading, setLoading] = useState(true);
  
  const isVIP = user && user.membership_type === 'vip';

  useEffect(() => {
    const fetchRandomProducts = async () => {
      try {
        setLoading(true);
        const { data } = await client.get('/products');
        if (data && data.length > 0) {
          // Xáo ngẫu nhiên sản phẩm và chọn ra 3 sản phẩm
          const shuffled = [...data].sort(() => 0.5 - Math.random());
          const selected = shuffled.slice(0, 3).map((prod, index) => {
            const tags = ["Limited Edition", "Best Seller", "Exclusive", "Hot Deal"];
            const originalPrice = prod.price || 0;
            const vipPrice = prod.vip_price || Math.round(originalPrice * 0.5);
            const discountPercent = originalPrice > 0 
              ? Math.round(((originalPrice - vipPrice) / originalPrice) * 100)
              : 50;

            return {
              id: prod.id,
              name: prod.name,
              originalPrice,
              vipPrice,
              discount: `Giảm ${discountPercent}%`,
              image: prod.image || "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=500&auto=format&fit=crop&q=60",
              tag: tags[index % tags.length]
            };
          });
          setVipDeals(selected);
        }
      } catch (err) {
        console.error('Error fetching products for special offers:', err);
      } finally {
        setLoading(false);
      }
    };

    if (isVIP) {
      fetchRandomProducts();
    }
  }, [isVIP]);

  return (
    <div style={styles.container}>
      {/* Background decoration */}
      <div style={styles.glowTop}></div>

      {isVIP ? (
        /* ================= VIP USER VIEW ================= */
        <div style={styles.vipContent}>
          {/* Hero Banner */}
          <div style={styles.heroBanner}>
            <div style={styles.heroLeft}>
              <div style={styles.vipBadge}>
                <Crown size={16} style={{ marginRight: '6px' }} />
                <span>MEMBER ĐẶC QUYỀN</span>
              </div>
              <h1 style={styles.heroTitle}>Thế Giới Ưu Đãi VIP</h1>
              <p style={styles.heroSub}>
                Chào mừng Quý khách {user?.name || ''} quay trở lại phân khu Thượng lưu. 
                Hãy trải nghiệm các bộ sưu tập giới hạn cùng mức giá ưu đãi độc quyền 50% chỉ dành riêng cho bạn.
              </p>
            </div>
            <div style={styles.heroRight}>
              <Sparkles size={80} color="#FFD700" style={styles.sparkleAnim} />
            </div>
          </div>

          {/* Benefits Grid */}
          <h2 style={styles.sectionTitle}>Đặc Quyền Của Bạn</h2>
          <div style={styles.benefitsGrid}>
            <div style={styles.benefitCard}>
              <div style={styles.benefitIconBox}>
                <Gift size={24} color="#FFD700" />
              </div>
              <h3 style={styles.benefitTitle}>Mã Quà Tặng VIP</h3>
              <p style={styles.benefitDesc}>Được nhận Voucher đặc biệt giảm thêm 20% mỗi tháng vào ví của bạn.</p>
            </div>
            <div style={styles.benefitCard}>
              <div style={styles.benefitIconBox}>
                <ShieldCheck size={24} color="#FFD700" />
              </div>
              <h3 style={styles.benefitTitle}>Bảo vệ đơn hàng</h3>
              <p style={styles.benefitDesc}>Bảo hiểm vận chuyển miễn phí 100%, đổi trả tận nhà không mất phí phát sinh.</p>
            </div>
            <div style={styles.benefitCard}>
              <div style={styles.benefitIconBox}>
                <Compass size={24} color="#FFD700" />
              </div>
              <h3 style={styles.benefitTitle}>Giao Hàng Ưu Tiên</h3>
              <p style={styles.benefitDesc}>Đơn hàng VIP được điều phối shipper riêng, thời gian giao hỏa tốc cực nhanh.</p>
            </div>
          </div>

          {/* Exclusive Products */}
          <div style={styles.exclusiveSection}>
            <h2 style={styles.sectionTitle}>Sản Phẩm Giới Hạn Tuần Này</h2>
            {loading ? (
              <div style={{ display: 'flex', justifyContent: 'center', padding: '40px', color: 'var(--text-muted)' }}>
                <span>Đang tải các ưu đãi đặc quyền...</span>
              </div>
            ) : (
              <div style={styles.productsGrid}>
                {vipDeals.map((deal) => (
                  <div key={deal.id} style={styles.productCard}>
                    <div style={styles.productImgContainer}>
                      <img src={deal.image} alt={deal.name} style={styles.productImg} />
                      <span style={styles.productTag}>{deal.tag}</span>
                    </div>
                    <div style={styles.productDetails}>
                      <h3 style={styles.productName}>{deal.name}</h3>
                      <div style={styles.priceRow}>
                        <span style={styles.priceOriginal}>{deal.originalPrice.toLocaleString()}₫</span>
                        <div style={styles.vipPriceBox}>
                          <span style={styles.vipPriceLabel}>GIÁ VIP:</span>
                          <span style={styles.priceVip}>{deal.vipPrice.toLocaleString()}₫</span>
                        </div>
                      </div>
                      <Link to={`/product/${deal.id}`} style={styles.buyBtn}>
                        Mua Ngay Đặc Quyền <ArrowRight size={16} style={{ marginLeft: '6px' }} />
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      ) : (
        /* ================= GUEST / CUSTOMER LOCKED VIEW ================= */
        <div style={styles.lockedContainer}>
          <div style={styles.lockCard}>
            <div style={styles.lockIconOuter}>
              <div style={styles.lockIconInner}>
                <Lock size={36} color="#FFB300" />
              </div>
            </div>
            
            <h2 style={styles.lockTitle}>Khu Vực Ưu Đãi Độc Quyền VIP</h2>
            <p style={styles.lockSubtitle}>
              Phân khu đặc quyền này hiện đang bị khóa. Nâng cấp tài khoản của bạn lên cấp độ <strong style={{ color: '#FFD700' }}>Thành viên VIP</strong> để ngay lập tức mở khóa:
            </p>

            <ul style={styles.lockList}>
              <li style={styles.lockListItem}>
                <Sparkles size={16} color="#FFD700" style={{ marginRight: '10px', flexShrink: 0 }} />
                <span>Giảm giá mặc định 10% toàn bộ hệ thống áp dụng tự động.</span>
              </li>
              <li style={styles.lockListItem}>
                <Sparkles size={16} color="#FFD700" style={{ marginRight: '10px', flexShrink: 0 }} />
                <span>Truy cập các bộ sưu tập giới hạn cao cấp giảm nửa giá (50%).</span>
              </li>
              <li style={styles.lockListItem}>
                <Sparkles size={16} color="#FFD700" style={{ marginRight: '10px', flexShrink: 0 }} />
                <span>Miễn phí vận chuyển toàn quốc không yêu cầu giá trị đơn hàng.</span>
              </li>
              <li style={styles.lockListItem}>
                <Sparkles size={16} color="#FFD700" style={{ marginRight: '10px', flexShrink: 0 }} />
                <span>Được phục vụ hỏa tốc bởi đội ngũ Shipper ưu tiên riêng biệt.</span>
              </li>
            </ul>

            <div style={styles.actionRow}>
              {user ? (
                <Link to="/profile" style={styles.upgradeBtn}>
                  Nâng Cấp VIP Ngay (99K/Tháng)
                </Link>
              ) : (
                <Link to="/login" style={styles.upgradeBtn}>
                  Đăng Nhập Để Trở Thành VIP
                </Link>
              )}
              <Link to="/" style={styles.backBtn}>
                Quay lại Trang chủ
              </Link>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

const styles = {
  container: {
    maxWidth: '1200px',
    margin: '40px auto',
    padding: '0 20px',
    minHeight: '70vh',
    position: 'relative',
  },
  glowTop: {
    position: 'absolute',
    top: '-10%',
    left: '50%',
    transform: 'translateX(-50%)',
    width: '400px',
    height: '400px',
    borderRadius: '50%',
    background: 'radial-gradient(circle, rgba(255, 215, 0, 0.08) 0%, rgba(255, 255, 255, 0) 70%)',
    zIndex: 0,
    pointerEvents: 'none',
  },
  lockedContainer: {
    display: 'flex',
    justifyContent: 'center',
    alignItems: 'center',
    padding: '60px 0',
    zIndex: 1,
    position: 'relative',
  },
  lockCard: {
    background: 'linear-gradient(135deg, #1e1e1e 0%, #111111 100%)',
    border: '1px solid rgba(255, 215, 0, 0.25)',
    borderRadius: '24px',
    padding: '50px 40px',
    maxWidth: '650px',
    textAlign: 'center',
    boxShadow: '0 15px 35px rgba(0, 0, 0, 0.4), 0 0 20px rgba(255, 215, 0, 0.05)',
    color: '#fff',
  },
  lockIconOuter: {
    display: 'inline-flex',
    padding: '16px',
    borderRadius: '50%',
    background: 'rgba(255, 179, 0, 0.1)',
    marginBottom: '25px',
  },
  lockIconInner: {
    display: 'inline-flex',
    padding: '16px',
    borderRadius: '50%',
    background: 'rgba(255, 179, 0, 0.15)',
    border: '1px solid rgba(255, 179, 0, 0.3)',
  },
  lockTitle: {
    fontSize: '28px',
    fontWeight: '800',
    letterSpacing: '-0.5px',
    marginBottom: '15px',
    background: 'linear-gradient(to right, #FFF, #FFD700)',
    WebkitBackgroundClip: 'text',
    WebkitTextFillColor: 'transparent',
  },
  lockSubtitle: {
    fontSize: '16px',
    color: '#ccc',
    lineHeight: '1.6',
    marginBottom: '30px',
  },
  lockList: {
    listStyle: 'none',
    padding: '20px',
    backgroundColor: 'rgba(255, 255, 255, 0.03)',
    borderRadius: '16px',
    border: '1px solid rgba(255, 255, 255, 0.05)',
    textAlign: 'left',
    marginBottom: '35px',
    display: 'flex',
    flexDirection: 'column',
    gap: '15px',
  },
  lockListItem: {
    display: 'flex',
    alignItems: 'flex-start',
    fontSize: '15px',
    color: '#ddd',
    lineHeight: '1.4',
  },
  actionRow: {
    display: 'flex',
    flexDirection: 'column',
    gap: '12px',
    alignItems: 'center',
  },
  upgradeBtn: {
    background: 'linear-gradient(90deg, #ffb300 0%, #ffd54f 100%)',
    color: '#000',
    textDecoration: 'none',
    padding: '14px 40px',
    borderRadius: '30px',
    fontWeight: '700',
    fontSize: '16px',
    boxShadow: '0 4px 15px rgba(255, 179, 0, 0.3)',
    transition: 'transform 0.2s, box-shadow 0.2s',
    display: 'inline-block',
    border: 'none',
    cursor: 'pointer',
    width: '80%',
  },
  backBtn: {
    color: '#aaa',
    fontSize: '14px',
    textDecoration: 'none',
    fontWeight: '500',
    transition: 'color 0.2s',
  },
  vipContent: {
    zIndex: 1,
    position: 'relative',
  },
  heroBanner: {
    background: 'linear-gradient(135deg, #111111 0%, #2a2205 100%)',
    border: '1px solid rgba(255, 215, 0, 0.2)',
    borderRadius: '24px',
    padding: '40px',
    color: '#fff',
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '40px',
    boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)',
  },
  heroLeft: {
    flex: 1,
    paddingRight: '20px',
  },
  vipBadge: {
    display: 'inline-flex',
    alignItems: 'center',
    backgroundColor: 'rgba(255, 215, 0, 0.1)',
    border: '1px solid rgba(255, 215, 0, 0.3)',
    color: '#FFD700',
    padding: '6px 12px',
    borderRadius: '20px',
    fontSize: '12px',
    fontWeight: '700',
    letterSpacing: '1px',
    marginBottom: '15px',
  },
  heroTitle: {
    fontSize: '36px',
    fontWeight: '800',
    marginBottom: '15px',
    color: '#FFD700',
  },
  heroSub: {
    fontSize: '16px',
    color: '#ddd',
    lineHeight: '1.6',
  },
  heroRight: {
    display: 'flex',
    justifyContent: 'center',
    alignItems: 'center',
    padding: '20px',
  },
  sectionTitle: {
    fontSize: '24px',
    fontWeight: '700',
    marginBottom: '20px',
    color: 'var(--text-main)',
  },
  benefitsGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))',
    gap: '20px',
    marginBottom: '50px',
  },
  benefitCard: {
    backgroundColor: '#fff',
    borderRadius: '16px',
    padding: '25px',
    boxShadow: 'var(--shadow-sm)',
    border: '1px solid #f0f0f0',
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'flex-start',
  },
  benefitIconBox: {
    padding: '12px',
    borderRadius: '12px',
    backgroundColor: 'rgba(255, 215, 0, 0.08)',
    marginBottom: '15px',
  },
  benefitTitle: {
    fontSize: '18px',
    fontWeight: '700',
    marginBottom: '8px',
    color: 'var(--text-main)',
  },
  benefitDesc: {
    fontSize: '14px',
    color: 'var(--text-muted)',
    lineHeight: '1.5',
  },
  exclusiveSection: {
    marginTop: '40px',
  },
  productsGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))',
    gap: '30px',
  },
  productCard: {
    backgroundColor: '#fff',
    borderRadius: '20px',
    overflow: 'hidden',
    boxShadow: 'var(--shadow-md)',
    border: '1px solid #eee',
    transition: 'transform 0.2s',
  },
  productImgContainer: {
    position: 'relative',
    height: '240px',
    backgroundColor: '#f5f5f5',
  },
  productImg: {
    width: '100%',
    height: '100%',
    objectFit: 'cover',
  },
  productTag: {
    position: 'absolute',
    top: '15px',
    left: '15px',
    backgroundColor: '#000',
    color: '#fff',
    padding: '5px 12px',
    borderRadius: '20px',
    fontSize: '11px',
    fontWeight: '700',
    letterSpacing: '0.5px',
  },
  productDetails: {
    padding: '20px',
  },
  productName: {
    fontSize: '18px',
    fontWeight: '700',
    marginBottom: '15px',
    color: 'var(--text-main)',
  },
  priceRow: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '20px',
    borderTop: '1px solid #f0f0f0',
    paddingTop: '15px',
  },
  priceOriginal: {
    fontSize: '14px',
    textDecoration: 'line-through',
    color: 'var(--text-muted)',
  },
  vipPriceBox: {
    textAlign: 'right',
  },
  vipPriceLabel: {
    fontSize: '10px',
    color: '#FF9800',
    fontWeight: '700',
    display: 'block',
  },
  priceVip: {
    fontSize: '20px',
    fontWeight: '800',
    color: '#e65100',
  },
  buyBtn: {
    display: 'flex',
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#111',
    color: '#fff',
    textDecoration: 'none',
    padding: '12px 20px',
    borderRadius: '25px',
    fontWeight: '600',
    fontSize: '14px',
    transition: 'background-color 0.2s',
  }
};

export default SpecialOffers;
