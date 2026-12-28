
type PageHeadingProps = {
  eyebrow: string;
  title: string;
  description: string;
};

export default function PageHeading({
  eyebrow,
  title,
  description,
}: PageHeadingProps) {
  return (
    <div className="page-heading">
      <div className="page-heading-content">
        <span className="page-eyebrow">{eyebrow}</span>
        <h1>{title}</h1>
        <p>{description}</p>
      </div>
    </div>
  );
}
