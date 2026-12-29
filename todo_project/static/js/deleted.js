
// Select All functionality
const selectAll = document.getElementById('selectAll');

const checkboxes = document.querySelectorAll(
    '.task-checkbox'
);

// Select or unselect all tasks
selectAll.addEventListener('change', function() {

    checkboxes.forEach(function(checkbox) {

        checkbox.checked = selectAll.checked;

    });

});


// Update Select All when individual checkboxes change
checkboxes.forEach(function(checkbox) {

    checkbox.addEventListener('change', function() {

        selectAll.checked = Array.from(checkboxes).every(
            checkbox => checkbox.checked
        );

    });

});


// Confirm Delete
function confirmDelete() {

    const selected = document.querySelectorAll(
        '.task-checkbox:checked'
    );

    const ids = Array.from(selected).map(
        checkbox => checkbox.value
    );

    if (ids.length === 0) {

        alert("Please select at least one task!");

        return false;
    }

    return confirm(
        "Are you sure you want to delete Task IDs: "
        + ids.join(", ") + "?"
    );
}

