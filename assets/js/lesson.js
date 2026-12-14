// Keep answers readable without JavaScript and when printing.
$("table").addClass("table table-striped");

$(".solution").each(function () {
  const heading = $(this).children("h2").first();
  if (!heading.length) return;

  const answer = $(this).children().not(heading).hide();
  const button = $('<button type="button" aria-expanded="false"></button>');
  button.append(heading.contents());
  heading.append(button);
  button.on("click", function () {
    const open = button.attr("aria-expanded") === "true";
    button.attr("aria-expanded", String(!open));
    answer.toggle(!open);
  });
});
