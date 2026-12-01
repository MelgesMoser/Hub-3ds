import "./SectionHeading.css";

export default function SectionHeading({ kicker, title, description }) {
  return (
    <header className="section-heading">
      <span className="section-kicker">{kicker}</span>
      <h2 className="section-title">{title}</h2>
      {description && <p className="section-description">{description}</p>}
    </header>
  );
}
